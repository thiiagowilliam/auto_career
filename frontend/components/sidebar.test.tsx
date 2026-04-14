import React from 'react';
import { render, screen } from '@testing-library/react';
import { Sidebar } from './sidebar';

test('renders sidebar with navigation links', () => {
  render(<Sidebar />);
  const dashboardLink = screen.getByText(/Dashboard/i);
  const reportsLink = screen.getByText(/Reports/i);
  expect(dashboardLink).toBeInTheDocument();
  expect(reportsLink).toBeInTheDocument();
});
