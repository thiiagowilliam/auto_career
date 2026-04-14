import { renderHook } from '@testing-library/react';
import { useSSE } from './use-sse';
import { fetchEventSource } from '@microsoft/fetch-event-source';

jest.mock('@microsoft/fetch-event-source');

test('should connect to SSE and receive data', async () => {
  const mockData = ['data 1', 'data 2'];
  (fetchEventSource as jest.Mock).mockImplementation((url, options) => {
    options.onmessage({ data: mockData[0] });
    options.onmessage({ data: mockData[1] });
  });

  const { result } = renderHook(() => useSSE('/api/analyze', { url: 'test' }));

  expect(result.current).toEqual(mockData);
});
