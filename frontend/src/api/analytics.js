import client from './client'

export async function fetchSummary() {
  const { data } = await client.get('/analytics/summary/')
  return data
}
