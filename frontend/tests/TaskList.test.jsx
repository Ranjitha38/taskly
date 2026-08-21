import { render, screen } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { TaskList } from '../src/components/TaskList.jsx';

describe('TaskList', () => {
  it('shows the empty state when there is nothing to do', () => {
    render(<TaskList tasks={[]} onComplete={vi.fn()} onDelete={vi.fn()} />);
    expect(screen.getByText(/nothing to do/i)).toBeTruthy();
  });

  it('renders one row per task', () => {
    const tasks = [
      { id: 1, title: 'buy milk', description: '', done: false },
      { id: 2, title: 'write tests', description: 'the good kind', done: true },
    ];
    render(<TaskList tasks={tasks} onComplete={vi.fn()} onDelete={vi.fn()} />);
    expect(screen.getAllByRole('listitem')).toHaveLength(2);
  });

  it('offers Done only for tasks that are still open', () => {
    const tasks = [{ id: 1, title: 'buy milk', description: '', done: true }];
    render(<TaskList tasks={tasks} onComplete={vi.fn()} onDelete={vi.fn()} />);
    expect(screen.queryByRole('button', { name: /done/i })).toBeNull();
  });
});
