import React from 'react';
import { render, screen, fireEvent, waitFor } from '@testing-library/react';
import Home from './page';

jest.mock('@/hooks/use-sse', () => ({
  useSSE: jest.fn(() => ['data 1', 'data 2']),
}));

test('renders dashboard and shows SSE data on analyze', async () => {
  render(<Home />);
  
  const analyzeButton = screen.getByText(/Analyze/i);
  fireEvent.click(analyzeButton);

  await waitFor(() => {
    expect(screen.getByText(/data 1/i)).toBeInTheDocument();
    expect(screen.getByText(/data 2/i)).toBeInTheDocument();
  });
});
