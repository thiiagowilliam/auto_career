import React from 'react';
import { render, screen } from '@testing-library/react';
import { ThemeProvider } from './theme-provider';

test('renders theme provider with children', () => {
  render(
    <ThemeProvider>
      <div>Child content</div>
    </ThemeProvider>
  );
  const childElement = screen.getByText(/Child content/i);
  expect(childElement).toBeInTheDocument();
});
