import assert from 'node:assert/strict';
import { readFileSync, readdirSync } from 'node:fs';
import { test } from 'node:test';
import { runInNewContext } from 'node:vm';

const read = relative => readFileSync(new URL(relative, import.meta.url), 'utf8');
const html = read('./index.html');
const serialized = html.match(/<script type="application\/json" id="assessment-data">([^<]+)<\/script>/)[1];
const banks = JSON.parse(serialized);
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

function start(data = banks, search = '') {
  const view = Object.fromEntries([
    'bank', 'assessment-data', 'progress', 'progress-text', 'title', 'exam', 'results',
    'question', 'feedback', 'play', 'result-note', 'score', 'retry', 'check', 'next', 'round-name'
  ].map(key => [key, new Element(key)]));
  view['assessment-data'].textContent = JSON.stringify(data);
  runInNewContext(code, {
    Math: { random: () => 0, floor: Math.floor, round: Math.round },
    location: { search }, URLSearchParams,
    document: {
      getElementById: name => view[name],
      createElement: kind => new Element(kind)
    }
  });
  return view;
}

test('standalone bundle embeds every bank exactly and safely', () => {
  const files = readdirSync(new URL('../course/assessments/', import.meta.url))
    .filter(file => file.endsWith('.json')).sort();
  assert.deepEqual(banks, files.map(file => {
    const input = JSON.parse(read('../course/assessments/' + file));
    return { id: file.slice(0, -5), title: input.title, questions: input.questions };
  }));
  assert.doesNotMatch(serialized, /[<>&]/);
  assert.doesNotMatch(html, /<script[^>]+ src=|<link[^>]+ href=/);
});


const group = view => view.question.children[0];
const current = view => group(view).children[0].textContent;
const radios = view => group(view).children.slice(1).map(label => label.children[0]);
const submit = (view, key) => {
  radios(view).find(input => Number(input.value) === key).fire('change');
  view.exam.fire('submit');
};

test('mixed round contains ten distinct prompts and grading follows shuffled keys', () => {
  const view = start();
  const unique = new Map(banks.flatMap(bank => bank.questions).map(q => [q.prompt, q]));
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
  view.retry.fire('click');
  assert.equal(view.results.hidden, true);
  assert.equal(view.progress.value, 0);
});

test('topic deep link is validated and a wrong answer explains the correct choice', () => {
  const target = banks.at(-1);
  const view = start(banks, '?quiz=' + target.id);
  assert.equal(view['round-name'].textContent, target.title);
  const q = target.questions.find(candidate => candidate.prompt === current(view));
  submit(view, (q.correct + 1) % q.choices.length);
  assert.equal(view.feedback.children[0].textContent, 'Correct answer: ' + q.choices[q.correct]);
  assert.equal(view.feedback.children[1].textContent, q.explanation);
  const invalid = start(banks, '?quiz=not-a-bank');
  assert.equal(invalid['round-name'].textContent, 'Mixed practice');
});

test('topic picker resets progress and rejects submit without a choice', () => {
  const view = start();
  view.exam.fire('submit');
  assert.equal(view.feedback.hidden, true);
  view.bank.value = banks[0].id;
  view.bank.fire('change');
  assert.equal(view['round-name'].textContent, banks[0].title);
  assert.equal(view.progress.value, 0);
});

test('markup-looking content is displayed as text', () => {
  const text = '<script>not HTML</script> & text';
  const view = start([{
    id: 'markup', title: text,
    questions: [{ id: 'm', prompt: text, choices: [text, 'Other'], correct: 0, explanation: text }]
  }]);
  assert.equal(current(view), text);
  submit(view, 0);
  assert.equal(view.feedback.children[1].textContent, text);
});
