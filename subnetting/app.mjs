import { buildBank, gradeCase } from './subnetting.mjs'

const bank = buildBank()
const byId = new Map(bank.map(item => [item.id, item]))
const ui = id => document.getElementById(id)
const storage = 'ccna-subnetting-session-v1'
const modes = new Set(['mixed', 'IPv4', 'IPv6'])
let state, inputs
const element = (kind, text) => {
  const node = document.createElement(kind)
  if (text !== undefined) node.textContent = text
  return node
}
function deck(mode, previous) {
  const ids = bank.filter(item => mode === 'mixed' || item.family === mode).map(item => item.id)
  for (let i = ids.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1))
    ;[ids[i], ids[j]] = [ids[j], ids[i]]
  }
  if (ids.length > 1 && ids[0] === previous) [ids[0], ids[1]] = [ids[1], ids[0]]
  return ids
}
function save() {
  try { localStorage.setItem(storage, JSON.stringify(state)) } catch {}
}
function restore() {
  try {
    const value = JSON.parse(localStorage.getItem(storage))
    const pool = bank.filter(q => value?.mode === 'mixed' || q.family === value?.mode)
    const q = byId.get(value?.ids?.[value?.index])
    if (q && modes.has(value.mode) && Array.isArray(value.ids) && value.ids.length === pool.length
        && new Set(value.ids).size === pool.length
        && value.ids.every(id => pool.includes(byId.get(id)))
        && [value.index, value.attempts, value.correct].every(n => Number.isSafeInteger(n) && n >= 0)
        && value.index < value.ids.length && value.correct <= value.attempts
        && typeof value.checked === 'boolean' && typeof value.hint === 'boolean'
        && value.answers && typeof value.answers === 'object' && !Array.isArray(value.answers)) {
      value.answers = Object.fromEntries(q.fields.map(({key}) =>
        [key, typeof value.answers[key] === 'string' ? value.answers[key].slice(0, 128) : '']))
      return value
    }
  } catch {}
  return null
}
function clearCase() {
  state.answers = {}
  state.checked = false
  state.hint = false
}
function updateScore() {
  ui('score').textContent = state.correct + ' correct / ' + state.attempts + ' checked'
}
function updateHint() {
  ui('hint').hidden = !state.hint
  ui('hint-button').setAttribute('aria-expanded', String(state.hint))
  ui('hint-button').textContent = state.hint ? 'Hide hint' : 'Show hint'
}
function feedback(moveFocus) {
  const q = byId.get(state.ids[state.index])
  const mark = gradeCase(q, state.answers)
  const box = ui('feedback')
  box.className = mark.correct ? '' : 'wrong'
  const headline = element('strong', mark.correct ? 'Correct' : 'Review your answers')
  const list = element('ul')
  for (const field of mark.fields) {
    list.append(element('li', field.label + ': ' + (field.correct ? 'correct' : 'expected ' + field.expected)))
  }
  box.replaceChildren(headline, list, element('p', q.explanation))
  box.hidden = false
  ui('check').disabled = true
  inputs.forEach(input => { input.readOnly = true })
  if (moveFocus) box.focus()
  return mark.correct
}
function render(moveFocus = false) {
  const q = byId.get(state.ids[state.index])
  ui('category').textContent = q.family
  ui('prompt').textContent = q.prompt
  ui('hint').textContent = q.hint
  ui('deck').textContent = 'Case ' + (state.index + 1) + ' of ' + state.ids.length + ' in this deck.'
  ui('feedback').hidden = true
  ui('feedback').replaceChildren()
  ui('check').disabled = false
  inputs = []
  ui('fields').replaceChildren(...q.fields.map((field, i) => {
    const row = element('div')
    row.className = 'field'
    const label = element('label', field.label)
    const input = element('input')
    input.id = 'answer-' + i
    label.htmlFor = input.id
    input.type = 'text'
    input.autocapitalize = 'off'
    input.autocomplete = 'off'
    input.spellcheck = false
    input.maxLength = 128
    input.value = state.answers[field.key] ?? ''
    if (field.placeholder) input.placeholder = field.placeholder
    input.addEventListener('input', () => {
      state.answers[field.key] = input.value
      save()
    })
    inputs.push(input)
    row.append(label, input)
    return row
  }))
  updateScore()
  updateHint()
  if (state.checked) feedback(false)
  if (moveFocus) ui('prompt').focus()
}
state = restore() ?? {mode: 'mixed', ids: deck('mixed'), index: 0, attempts: 0, correct: 0, answers: {}, checked: false, hint: false}
ui('mode').value = state.mode
ui('mode').addEventListener('change', () => {
  const previous = state.ids[state.index]
  state.mode = ui('mode').value
  state.ids = deck(state.mode, previous)
  state.index = 0
  clearCase()
  render(true)
  save()
})
ui('hint-button').addEventListener('click', () => {
  state.hint = !state.hint
  updateHint()
  save()
})
ui('practice').addEventListener('submit', event => {
  event.preventDefault()
  if (state.checked) return
  const missing = inputs.find(input => !input.value.trim())
  if (missing) {
    const box = ui('feedback')
    box.className = 'wrong'
    box.replaceChildren(element('p', 'Fill in each field before checking.'))
    box.hidden = false
    missing.focus()
    return
  }
  const q = byId.get(state.ids[state.index])
  state.answers = Object.fromEntries(q.fields.map(({key}, i) => [key, inputs[i].value]))
  state.checked = true
  state.attempts++
  if (feedback(true)) state.correct++
  updateScore()
  save()
})
ui('next').addEventListener('click', () => {
  state.index++
  if (state.index >= state.ids.length) {
    state.ids = deck(state.mode, state.ids.at(-1))
    state.index = 0
  }
  clearCase()
  render(true)
  save()
})
render()
save()
