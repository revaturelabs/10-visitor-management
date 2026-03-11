import { Typography, Grid, Card, CardContent } from '@mui/material';
import PageHeader from '../components/layout/PageHeader';
import { useVisitorList } from '../hooks/useVisitors';

export default function DashboardPage() {
  const { data, total, loading } = useVisitorList({ page: 1, limit: 100 });

  const preRegisteredCount = data.filter((v) => v.status === 'pre_registered').length;
  const checkedInCount = data.filter((v) => v.status === 'checked_in').length;
  const checkedOutCount = data.filter((v) => v.status === 'checked_out').length;
  const cancelledCount = data.filter((v) => v.status === 'cancelled').length;

  const stats = [
    { label: 'Total Visitors', value: total, color: '#1976d2' },
    { label: 'Pre-registered', value: preRegisteredCount, color: '#ed6c02' },
    { label: 'Checked In', value: checkedInCount, color: '#0288d1' },
    { label: 'Checked Out', value: checkedOutCount, color: '#757575' },
    { label: 'Cancelled', value: cancelledCount, color: '#d32f2f' },
  ];

  return (
    <>
      <PageHeader title="Dashboard" />
      <Grid container spacing={3}>
        {stats.map((stat) => (
          <Grid item xs={12} sm={6} md={3} key={stat.label}>
            <Card>
              <CardContent>
                <Typography variant="subtitle2" color="text.secondary">
                  {stat.label}
                </Typography>
                <Typography variant="h4" sx={{ color: stat.color, mt: 1 }}>
                  {loading ? '...' : stat.value}
                </Typography>
              </CardContent>
            </Card>
          </Grid>
        ))}
      </Grid>
    </>
  );
}
