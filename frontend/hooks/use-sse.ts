import { useState, useEffect } from 'react';
import { fetchEventSource } from '@microsoft/fetch-event-source';

export function useSSE(url: string, body: any) {
  const [data, setData] = useState<string[]>([]);

  useEffect(() => {
    const ctrl = new AbortController();

    fetchEventSource(url, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(body),
      onmessage(ev) {
        setData((prevData) => [...prevData, ev.data]);
      },
      signal: ctrl.signal,
    });

    return () => {
      ctrl.abort();
    };
  }, [url, body]);

  return data;
}
