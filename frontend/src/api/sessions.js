import client from './client'

export async function listSessions(page = 1) {
  const { data } = await client.get(`/analytics/sessions/?page=${page}`)
  return data
}
