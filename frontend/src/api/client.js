/** Browser-side wrapper over the Taskly API. Every call funnels through `request`
 *  so a non-2xx becomes one Error shape the UI can render. */

const BASE = import.meta.env?.VITE_API_URL || 'http://localhost:8000/api/tasks';

async function request(path = '', options = {}) {
  const response = await fetch(`${BASE}${path}`, {
    headers: { 'Content-Type': 'application/json' },
    ...options,
  });
  if (!response.ok) {
    throw new Error(`Request failed (${response.status})`);
  }
  return response.status === 204 ? null : response.json();
}

export const fetchTasks = ({ includeDone = false } = {}) =>
  request(`?include_done=${includeDone}`);

export const createTask = (title, description = '') =>
  request('', { method: 'POST', body: JSON.stringify({ title, description }) });

export const completeTask = (id) => request(`/${id}/complete`, { method: 'POST' });

export const deleteTask = (id) => request(`/${id}`, { method: 'DELETE' });
