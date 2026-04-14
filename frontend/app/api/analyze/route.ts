import { NextResponse } from 'next/server';

export async function POST(req: Request) {
  const body = await req.json();
  const backendUrl = 'http://localhost:8000/analyze';

  const response = await fetch(backendUrl, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify(body),
  });

  return new Response(response.body, {
    headers: {
      'Content-Type': 'text/event-stream',
    },
  });
}
