import { useState } from 'react';

/** Single-field add form. Submitting an empty title is a no-op, not an error —
 *  hitting enter on an empty box is a slip, and slips do not deserve red text. */
export function TaskForm({ onCreate }) {
  const [title, setTitle] = useState('');

  return (
    <form
      className="task-form"
      onSubmit={(e) => {
        e.preventDefault();
        const trimmed = title.trim();
        if (!trimmed) return;
        onCreate(trimmed);
        setTitle('');
      }}
    >
      <input
        value={title}
        onChange={(e) => setTitle(e.target.value)}
        placeholder="What needs doing?"
        aria-label="Task title"
      />
      <button type="submit">Add</button>
    </form>
  );
}
