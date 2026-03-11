import { useParams } from 'react-router-dom';
import PageHeader from '../components/layout/PageHeader';
import VisitorDetail from '../components/visitors/VisitorDetail';
import { useVisitorDetail } from '../hooks/useVisitors';

export default function VisitorDetailPage() {
  const { id } = useParams<{ id: string }>();
  const { data, loading, error } = useVisitorDetail(id);

  return (
    <>
      <PageHeader title="Visitor Details" />
      <VisitorDetail data={data} loading={loading} error={error} />
    </>
  );
}
