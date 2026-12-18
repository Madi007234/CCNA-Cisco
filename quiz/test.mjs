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

function start(data = banks) {
  const view = Object.fromEntries([
    'bank', 'assessment-data', 'progress', 'progress-text', 'title', 'exam', 'results',
    'questions', 'review', 'play', 'result-note', 'score', 'retry', 'pick'
  ].map(key => [key, new Element(key)]));
  view['assessment-data'].textContent = JSON.stringify(data);
  runInNewContext(code, {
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

test('radio choice, submit, per-question feedback and retry use the actual UI script', () => {
  const view = start();
  const question = banks[0].questions[0];
  const group = view.questions.children[0];
  const choice = group.children[question.correct + 1].children[0];
  assert.equal(choice.type, 'radio');
  choice.fire('change');
  assert.equal(view.progress.value, 1);
  view.exam.fire('submit');
  assert.equal(view.score.textContent, '1 / ' + banks[0].questions.length + ' correct');
  assert.equal(view.review.children[0].children[1].textContent, 'Correct');
  assert.equal(view.score.focused, true);
  view.retry.fire('click');
  assert.equal(view.progress.value, 0);
  assert.equal(view.results.hidden, true);
  assert.equal(view.questions.querySelector('input').focused, true);
});

test('selecting a bank resets progress and treats blanks as unanswered', () => {
  const view = start();
  const next = banks.at(-1);
  view.bank.value = next.id;
  view.bank.fire('change');
  assert.equal(view.title.textContent, next.title);
  view.exam.fire('submit');
  assert.equal(view.score.textContent, '0 / ' + next.questions.length + ' correct');
  assert.equal(view.review.children[0].children[1].textContent, 'Unanswered');
});

test('data that looks like markup is inserted as text', () => {
  const text = '<script>not HTML</script> & text';
  const view = start([{
    id: 'markup', title: text,
    questions: [{ prompt: text, choices: [text, 'Other'], correct: 0, explanation: text }]
  }]);
  assert.equal(view.title.textContent, text);
  view.exam.fire('submit');
  assert.equal(view.review.children[0].children.at(-1).textContent, text);
});
