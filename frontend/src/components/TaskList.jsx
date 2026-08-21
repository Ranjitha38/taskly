/** Renders the tasks, or the empty state when there are none. */
export function TaskList({ tasks, onComplete, onDelete }) {
  if (!tasks.length) {
    return <p className="empty">Nothing to do. Add a task above.</p>;
  }
  return (
    <ul className="task-list">
      {tasks.map((task) => (
        <li key={task.id} className={task.done ? 'task done' : 'task'}>
          <span className="title">{task.title}</span>
          {task.description ? <span className="desc">{task.description}</span> : null}
          <div className="actions">
            {!task.done ? (
              <button type="button" onClick={() => onComplete(task.id)}>Done</button>
            ) : null}
            <button type="button" className="danger" onClick={() => onDelete(task.id)}>
              Delete
            </button>
          </div>
        </li>
      ))}
    </ul>
  );
}
