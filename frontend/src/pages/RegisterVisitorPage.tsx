import { useNavigate } from 'react-router-dom';
import { Snackbar, Alert } from '@mui/material';
import PageHeader from '../components/layout/PageHeader';
import VisitorForm from '../components/visitors/VisitorForm';
import { useRegisterVisitor } from '../hooks/useVisitors';

export default function RegisterVisitorPage() {
  const navigate = useNavigate();
  const { mutate, loading, error, success } = useRegisterVisitor();

  const handleSubmit = async (data: any) => {
    await mutate(data);
  };

  return (
    <>
      <PageHeader title="Register Visitor" />
      <VisitorForm onSubmit={handleSubmit} loading={loading} error={error} />
      <Snackbar
        open={success}
        autoHideDuration={2000}
        onClose={() => navigate('/visitors')}
      >
        <Alert severity="success" variant="filled">
          Visitor registered successfully!
        </Alert>
      </Snackbar>
    </>
  );
}
