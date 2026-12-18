import assert from 'node:assert/strict';
import { readFileSync, existsSync } from 'node:fs';
import { test } from 'node:test';
import { runInNewContext } from 'node:vm';

const read = relative => readFileSync(new URL(relative, import.meta.url), 'utf8');
const bankPath = new URL('./drive-bank.json', import.meta.url);
const stored = existsSync(bankPath);
const sample = { title: 'Synthetic test fixture', questions: Array.from({ length: 12 }, (_, i) => ({
  id: String(i), prompt: 'Question ' + i, choices: ['A', 'B', 'C'], correct: i % 3, explanation: 'Example feedback'
})) };
const source = stored ? JSON.parse(read('./drive-bank.json')) : sample;
const html = stored ? read('./index.html') : read('./template.html').replace('__ASSESSMENT_DATA__', JSON.stringify({ questions: sample.questions }));
const serialized = html.match(/<script type="application\/json" id="assessment-data">([^<]+)<\/script>/)[1];
const bank = JSON.parse(serialized);
const code = html.match(/<script>\n([\s\S]+?)<\/script>/)[1];

class Element {
  constructor(kind) {
    this.kind = kind;
    this.children = [];
    this.handlers = {};
    this.value = '';
    this.hidden = false;
  }
  append(...nodes) {
    this.children.push(...nodes);
    if (this.kind === 'bank' && !this.value) this.value = nodes[0].value;
  }
  replaceChildren(...nodes) { this.children = nodes; }
  addEventListener(name, handler) { this.handlers[name] = handler; }
  fire(name) { this.handlers[name]({ preventDefault() {} }); }
  querySelector(kind) {
    for (const child of this.children) {
      if (child.kind === kind) return child;
      const match = child.querySelector(kind);
      if (match) return match;
    }
    return undefined;
  }
  focus() { this.focused = true; }
}

function start(data = bank) {
  const view = Object.fromEntries([
    'assessment-data', 'progress', 'progress-text', 'title', 'exam', 'results',
    'question', 'feedback', 'play', 'result-note', 'score', 'retry', 'check', 'next',
    'review', 'missed-list', 'retry-missed'
  ].map(key => [key, new Element(key)]));
  view['assessment-data'].textContent = JSON.stringify(data);
  runInNewContext(code, {
    Math: { random: () => 0, floor: Math.floor, round: Math.round },
    document: {
      getElementById: name => view[name],
      createElement: kind => new Element(kind)
    }
  });
  return view;
}

test('only the designated bank is embedded and data cannot close the script', () => {
  assert.deepEqual(Object.keys(bank), ['questions']);
  assert.equal(bank.questions.length, source.questions.length);
  const family = /^(?:Window TCP|OSPF OSPF|Route RT|Flow TCP|Trunk VLAN|Address IPv[46]|STP STP|Design IP[46]|Wildcard ACL|Bundle EC|ARP ARP|Plan IPv[46]|Static RT|Console CLI|Case APP|IPv[46] IP[46]|NAT pool|SVI VLAN|Ticket NF|Frame ETH|Topology NF|ACL trace|ACL interface)-[0-9]+:[ \t]*/i;
  const wrapper = /^(?:(?:Review|Variant) +[0-9]+(?: *\((?:week|module) +[0-9]+\))?|(?:Week|Module) +[0-9]+):[ \t]*/i;
  for (const [i, original] of source.questions.entries()) {
    const { id, prompt, choices, correct, explanation } = original;
    let expected = prompt;
    for (;;) {
      const candidate = expected.replace(wrapper, '').replace(family, '');
      if (candidate === expected) break;
      expected = candidate;
    }
    assert.deepEqual(bank.questions[i], { id, prompt: expected.trim() ? expected : prompt, choices, correct, explanation });
  }
  assert.equal(new Set(bank.questions.map(q => q.id)).size, bank.questions.length);
  assert.doesNotMatch(serialized, /[<>&]/);
  assert.doesNotMatch(html, /<select\\b|<script[^>]+ src=|<link[^>]+ href=/);
});

test('the reported Review week and trunk IDs are stripped without changing 802.1Q', {skip: !stored}, () => {
  const prefix = 'Review 365171 (week 10): Trunk VLAN-267656: ';
  const original = source.questions.find(q => q.prompt.startsWith(prefix));
  assert.ok(original, 'expected the reported source question');
  const display = bank.questions.find(q => q.id === original.id).prompt;
  assert.equal(display, original.prompt.slice(prefix.length));
  assert.match(display, /^On an 802\.1Q trunk,/);
});

const group = view => view.question.children[0];
const current = view => group(view).children[0].textContent;
const radios = view => group(view).children.slice(1).map(label => label.children[0]);
const submit = (view, key) => {
  radios(view).find(input => Number(input.value) === key).fire('change');
  view.exam.fire('submit');
};

test('round contains ten distinct prompts and grading follows shuffled keys', () => {
  const view = start(sample);
  const unique = new Map(sample.questions.map(q => [q.prompt, q]));
  const prompts = new Set();
  for (let i = 0; i < 10; i++) {
    const prompt = current(view);
    const q = unique.get(prompt);
    prompts.add(prompt);
    assert.notEqual(radios(view)[0].value, '0');
    submit(view, q.correct);
    assert.equal(view.feedback.children[0].textContent, 'Correct');
    assert.equal(view.feedback.focused, true);
    view.exam.fire('submit');
    view.next.fire('click');
  }
  assert.equal(prompts.size, 10);
  assert.equal(view.results.hidden, false);
  assert.equal(view.score.textContent, '10 / 10 correct');
  assert.equal(view['retry-missed'].hidden, true);
  view.retry.fire('click');
  assert.equal(view.results.hidden, true);
  assert.equal(view.progress.value, 0);
});

test('wrong answers show the original explanation and blank submit is ignored', () => {
  const view = start(sample);
  view.exam.fire('submit');
  assert.equal(view.feedback.hidden, true);
  const q = sample.questions.find(candidate => candidate.prompt === current(view));
  submit(view, (q.correct + 1) % q.choices.length);
  assert.equal(view.feedback.children[0].textContent, 'Correct answer: ' + q.choices[q.correct]);
  assert.equal(view.feedback.children[1].textContent, q.explanation);
});

test('markup-looking content is displayed as text', () => {
  const text = '<script>not HTML</script> & text';
  const view = start({
    id: 'markup', title: text,
    questions: [{ id: 'm', prompt: text, choices: [text, 'Other'], correct: 0, explanation: text }]
  });
  assert.equal(current(view), text);
  submit(view, 0);
  assert.equal(view.feedback.children[1].textContent, text);
});

test('practice page does not show the removed footer note', () => {
  assert.doesNotMatch(html, /Original practice questions|Your progress stays on this page/);
});


test('missed answers can be reviewed or retried without duplicating the score', () => {
  const sampleText = '<b>not markup</b>';
  const data = { questions: [
    { id: 'a', prompt: sampleText, choices: ['First', 'Second'], correct: 0, explanation: 'Reason' },
    { id: 'b', prompt: 'Other question', choices: ['One', 'Two'], correct: 1, explanation: 'Other reason' }
  ] };
  const view = start(data);
  for (let i = 0; i < 2; i++) {
    const q = data.questions.find(item => item.prompt === current(view));
    submit(view, q.id === 'a' ? 1 : q.correct);
    view.next.fire('click');
  }
  assert.equal(view.score.textContent, '1 / 2 correct');
  assert.equal(view.review.hidden, false);
  assert.equal(view['missed-list'].children.length, 1);
  assert.deepEqual(view['missed-list'].children[0].children.map(item => item.textContent), [
    sampleText, 'Your answer: Second', 'Correct answer: First', 'Reason'
  ]);
  assert.equal(view['retry-missed'].textContent, 'Retry missed (1)');
  view['retry-missed'].fire('click');
  assert.equal(view.results.hidden, true);
  assert.equal(view['missed-list'].children.length, 0);
  assert.equal(current(view), sampleText);
  assert.equal(view['progress-text'].textContent, 'Question 1 of 1');
  submit(view, 0);
  view.next.fire('click');
  assert.equal(view.score.textContent, '1 / 1 correct');
  assert.equal(view['retry-missed'].hidden, true);
});

test('a round skips equivalent prompts without changing the source bank', () => {
  const q = { prompt: 'Example prompt', choices: ['a', 'b'], correct: 0, explanation: 'Reason' };
  const view = start({ questions: [
    { ...q, id: 'a' }, { ...q, id: 'b', prompt: 'example   Prompt' }
  ] });
  assert.equal(view['progress-text'].textContent, 'Question 1 of 1');
});
