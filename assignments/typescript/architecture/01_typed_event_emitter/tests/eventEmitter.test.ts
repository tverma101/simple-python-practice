const { EventEmitter } = require('../eventEmitter.ts');

test('subscribe and emit delivers args in order', () => {
  const emitter = new EventEmitter();
  const seen = [];
  emitter.on('login', (name, id) => { seen.push(name); seen.push(id); });
  emitter.emit('login', 'Maya', 7);
  assertEq(['Maya', 7], seen);
});

test('two handlers both fire', () => {
  const emitter = new EventEmitter();
  const calls = [];
  emitter.on('logout', (name) => { calls.push(name); });
  emitter.on('logout', (name) => { calls.push(name + '!'); });
  emitter.emit('logout', 'Maya');
  assertEq(['Maya', 'Maya!'], calls);
});

test('off stops delivery', () => {
  const emitter = new EventEmitter();
  const seen = [];
  const handler = (name, id) => { seen.push(name); seen.push(id); };
  emitter.on('login', handler);
  emitter.emit('login', 'Maya', 7);
  emitter.off('login', handler);
  emitter.emit('login', 'Jordan', 8);
  assertEq(['Maya', 7], seen);
});

test('emit with no handlers is a no-op', () => {
  const emitter = new EventEmitter();
  emitter.emit('login', 'Maya', 7);
  emitter.emit('logout', 'Maya');
  assertTrue(true);
});
