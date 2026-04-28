import { AppShell } from '../components/layout/AppShell'
import { ChatWidget } from '../components/chat/ChatWidget'
import { ErrorBoundary } from '../components/ui/ErrorBoundary'

export default function ChatPage() {
  return (
    <AppShell>
      <ErrorBoundary>
        <ChatWidget />
      </ErrorBoundary>
    </AppShell>
  )
}
