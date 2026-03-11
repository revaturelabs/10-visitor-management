import { Routes, Route, Navigate } from 'react-router-dom';
import { useAuth } from './context/AuthContext';
import AppShell from './components/layout/AppShell';
import LoginPage from './pages/LoginPage';
import DashboardPage from './pages/DashboardPage';
import VisitorsPage from './pages/VisitorsPage';
import VisitorDetailPage from './pages/VisitorDetailPage';
import RegisterVisitorPage from './pages/RegisterVisitorPage';
import ComingSoonPage from './pages/ComingSoonPage';

function ProtectedRoute({ children }: { children: React.ReactNode }) {
  const { isAuthenticated } = useAuth();
  if (!isAuthenticated) return <Navigate to="/login" replace />;
  return <AppShell>{children}</AppShell>;
}

export default function App() {
  return (
    <Routes>
      <Route path="/login" element={<LoginPage />} />
      <Route
        path="/"
        element={
          <ProtectedRoute>
            <DashboardPage />
          </ProtectedRoute>
        }
      />
      <Route
        path="/visitors"
        element={
          <ProtectedRoute>
            <VisitorsPage />
          </ProtectedRoute>
        }
      />
      <Route
        path="/visitors/new"
        element={
          <ProtectedRoute>
            <RegisterVisitorPage />
          </ProtectedRoute>
        }
      />
      <Route
        path="/visitors/:id"
        element={
          <ProtectedRoute>
            <VisitorDetailPage />
          </ProtectedRoute>
        }
      />
      <Route
        path="/check-in-out"
        element={
          <ProtectedRoute>
            <ComingSoonPage ucName="UC-03: Check-in/Check-out Visitor" />
          </ProtectedRoute>
        }
      />
      <Route
        path="/occupancy"
        element={
          <ProtectedRoute>
            <ComingSoonPage ucName="UC-04: Real-time Occupancy Dashboard" />
          </ProtectedRoute>
        }
      />
      <Route path="*" element={<Navigate to="/" replace />} />
    </Routes>
  );
}
