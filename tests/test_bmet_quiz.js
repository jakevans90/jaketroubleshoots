const test = require('node:test');
const assert = require('node:assert/strict');
const { readFileSync } = require('node:fs');
const { runInNewContext } = require('node:vm');
const { join } = require('node:path');

const script = readFileSync(join(__dirname, '../bmet-quiz.js'), 'utf8');
const bank = JSON.parse(readFileSync(join(__dirname, '../data/bmet-questions.json'), 'utf8'));

async function loadQuiz(questions, ok = true) {
  const ids = ['question', 'options', 'feedback', 'quiz-explanation', 'quiz-next'];
  const elements = Object.fromEntries(ids.map(id => [id, element()]));
  function element() {
    return {
      style: {}, children: [], hidden: true, attributes: {},
      set innerHTML(_) { this.children = []; },
      setAttribute(name, value) { this.attributes[name] = value; },
      addEventListener(name, listener) { if (name === 'click') this.onclick = listener; },
      appendChild(child) { this.children.push(child); },
      querySelectorAll() { return this.children; },
      focus() { this.focused = true; },
    };
  }
  const sandbox = {
    document: { getElementById: id => elements[id], createElement: element },
    fetch: async () => ({ ok, status: 503, json: async () => structuredClone(questions) }),
    Math: { random: () => 0.5 }, // Keep question and option order deterministic.
    console: { error() {} },
    setTimeout() { assert.fail('The quiz must not schedule an automatic advance'); },
  };
  runInNewContext(script, sandbox);
  await new Promise(resolve => setImmediate(resolve));
  return elements;
}

test('answer feedback persists until Next, with reviewed rationale only', async () => {
  const data = [
    { q: 'Reviewed', options: ['Right', 'Wrong'], answer: 0, explanation: 'A reason.', explanationReviewed: true },
    { q: 'Not reviewed', options: ['Wrong', 'Right'], answer: 1, explanation: 'Not for display.' },
  ];
  const elements = await loadQuiz(data);
  const { question, options, feedback, 'quiz-explanation': why, 'quiz-next': next } = elements;
  assert.equal(next.hidden, true);
  options.children[1].onclick();
  assert.match(feedback.textContent, /Correct answer: Right/);
  assert.equal(question.innerText, 'Reviewed');
  assert.equal(why.textContent, 'A reason.');
  assert.equal(why.hidden, false);
  assert.equal(next.hidden, false);
  assert.equal(options.children[0].attributes['aria-disabled'], 'true');
  options.children[0].onclick();
  assert.match(feedback.textContent, /Not quite/);
  next.onclick();
  assert.equal(question.innerText, 'Not reviewed');
  assert.equal(question.focused, true);
  assert.equal(feedback.textContent, '');
  assert.equal(why.textContent, '');
  assert.equal(next.hidden, true);
  options.children[1].onclick();
  assert.equal(feedback.textContent, 'Correct!');
  assert.equal(why.hidden, true);
  assert.equal(next.hidden, false);
  next.onclick();
  assert.equal(question.innerText, 'Reviewed');
});

test('the quiz gives visible feedback when the questions request fails', async () => {
  const elements = await loadQuiz([], false);
  assert.match(elements.feedback.textContent, /couldn’t be loaded/);
  assert.equal(elements['quiz-next'].hidden, true);
});

test('reviewed explanations are nonempty and limited to electronics fundamentals', () => {
  const reviewed = bank.filter(question => question.explanationReviewed);
  assert.ok(reviewed.length > 0);
  for (const question of reviewed) {
    assert.equal(question.topic, 'Electronics Fundamentals');
    assert.ok(question.explanation.trim());
    assert.ok(Number.isInteger(question.answer));
    assert.ok(question.options[question.answer]);
  }
});
