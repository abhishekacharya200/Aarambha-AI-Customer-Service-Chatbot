import client from './client'

export async function postMessage({ sessionId, message, platform = 'web', userId = 'anonymous' }) {
  const { data } = await client.post('/chat/', {
    session_id: sessionId || undefined,
    message,
    platform,
    user_id: userId,
  })
  return data
}

export async function getHistory(sessionId) {
  const { data } = await client.get(`/chat/sessions/${sessionId}/history/`)
  return data
}

export async function closeSession(sessionId) {
  const { data } = await client.delete(`/chat/sessions/${sessionId}/`)
  return data
}
