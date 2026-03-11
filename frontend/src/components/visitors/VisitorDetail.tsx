import { Box, Typography, Paper, Grid, Divider, Skeleton } from '@mui/material';
import { Visitor } from '../../types/visitor.types';
import StatusChip from '../common/StatusChip';
import ErrorAlert from '../common/ErrorAlert';
import { formatDate, capitalize } from '../../utils/formatters';

interface VisitorDetailProps {
  data: Visitor | null;
  loading: boolean;
  error: string | null;
}

export default function VisitorDetail({ data, loading, error }: VisitorDetailProps) {
  if (error) return <ErrorAlert message={error} />;
  if (loading) {
    return (
      <Paper sx={{ p: 3 }}>
        {Array.from({ length: 8 }).map((_, i) => (
          <Skeleton key={i} height={40} sx={{ mb: 1 }} />
        ))}
      </Paper>
    );
  }
  if (!data) return null;

  return (
    <Paper sx={{ p: 3 }}>
      <Typography variant="h6" gutterBottom>
        {data.visitor_id}
      </Typography>
      <Divider sx={{ mb: 2 }} />
      <Grid container spacing={2}>
        <Grid item xs={12} sm={6}>
          <Typography variant="subtitle2" color="text.secondary">
            Name
          </Typography>
          <Typography>{data.name}</Typography>
        </Grid>
        <Grid item xs={12} sm={6}>
          <Typography variant="subtitle2" color="text.secondary">
            Email
          </Typography>
          <Typography>{data.email}</Typography>
        </Grid>
        <Grid item xs={6} sm={3}>
          <Typography variant="subtitle2" color="text.secondary">
            Phone
          </Typography>
          <Typography>{data.phone}</Typography>
        </Grid>
        <Grid item xs={6} sm={3}>
          <Typography variant="subtitle2" color="text.secondary">
            Company
          </Typography>
          <Typography>{data.company}</Typography>
        </Grid>
        <Grid item xs={6} sm={3}>
          <Typography variant="subtitle2" color="text.secondary">
            Purpose
          </Typography>
          <Typography>{capitalize(data.purpose)}</Typography>
        </Grid>
        <Grid item xs={6} sm={3}>
          <Typography variant="subtitle2" color="text.secondary">
            Status
          </Typography>
          <StatusChip status={data.status} />
        </Grid>
        <Grid item xs={6} sm={4}>
          <Typography variant="subtitle2" color="text.secondary">
            Host Name
          </Typography>
          <Typography>{data.host_name}</Typography>
        </Grid>
        <Grid item xs={6} sm={4}>
          <Typography variant="subtitle2" color="text.secondary">
            Host Department
          </Typography>
          <Typography>{data.host_department}</Typography>
        </Grid>
        <Grid item xs={6} sm={4}>
          <Typography variant="subtitle2" color="text.secondary">
            Expected Date
          </Typography>
          <Typography>{data.expected_date}</Typography>
        </Grid>
        {data.check_in_time && (
          <Grid item xs={6}>
            <Typography variant="subtitle2" color="text.secondary">
              Check-in Time
            </Typography>
            <Typography>{formatDate(data.check_in_time)}</Typography>
          </Grid>
        )}
        {data.check_out_time && (
          <Grid item xs={6}>
            <Typography variant="subtitle2" color="text.secondary">
              Check-out Time
            </Typography>
            <Typography>{formatDate(data.check_out_time)}</Typography>
          </Grid>
        )}
        <Grid item xs={6}>
          <Typography variant="subtitle2" color="text.secondary">
            Registered By
          </Typography>
          <Typography>{data.created_by_name}</Typography>
        </Grid>
        <Grid item xs={6}>
          <Typography variant="subtitle2" color="text.secondary">
            Created At
          </Typography>
          <Typography>{formatDate(data.created_at)}</Typography>
        </Grid>
      </Grid>
    </Paper>
  );
}
