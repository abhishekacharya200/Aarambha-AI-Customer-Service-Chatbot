import { useQuery } from '@tanstack/react-query'
import { fetchSummary } from '../api/analytics'

export function useAnalytics() {
  return useQuery({
    queryKey: ['analytics-summary'],
    queryFn: fetchSummary,
    refetchInterval: 30_000,
  })
}
