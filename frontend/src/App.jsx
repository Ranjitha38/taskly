import { useCallback, useEffect, useState } from 'react';

import { createTask, deleteTask, fetchTasks, completeTask } from './api/client.js';
import { TaskForm } from './components/TaskForm.jsx';
import { TaskList } from './components/TaskList.jsx';

/** Screen shell: owns the task list and the one place it is refreshed from. */
export function App() {
  const [tasks, setTasks] = useState([]);
  const [showDone, setShowDone] = useState(false);
  const [error, setError] = useState('');

  const reload = useCallback(async () => {
    try {
      setTasks(await fetchTasks({ includeDone: showDone }));
      setError('');
    } catch (e) {
      setError(e.message);
    }
  }, [showDone]);

  useEffect(() => {
    reload();
  }, [reload]);

  return (
    <main className="app">
      <h1>Taskly</h1>
      <TaskForm onCreate={async (title) => { await createTask(title); reload(); }} />
      <label className="toggle">
        <input type="checkbox" checked={showDone} onChange={(e) => setShowDone(e.target.checked)} />
        Show completed
      </label>
      {error ? <p className="error">{error}</p> : null}
      <TaskList
        tasks={tasks}
        onComplete={async (id) => { await completeTask(id); reload(); }}
        onDelete={async (id) => { await deleteTask(id); reload(); }}
      />
    </main>
  );
}
