Implement `class EventEmitter<Events extends Record<string, unknown[]>>` in `eventEmitter.ts`. The lesson events type is `{ login: [string, number]; logout: [string] }`. Keep the typed `on`, `emit`, and `off` signatures from the starter.

1. Store handlers in a `Map` from event name to a handler array.
2. `on` appends the handler to that event list, creating the list if needed.
3. `emit` calls every handler for the event in subscription order with `...args`; an event with no handlers is a no-op.
4. `off` removes only the given handler from that event list.
5. Run `ducky test`.

Example: `emitter.on('login', handler)` then `emitter.emit('login', 'Maya', 7)` calls `handler('Maya', 7)`.

Trap: calling only the first handler, or removing every handler in `off`, fails the two-handler and off tests - iterate the full list and filter by identity.
