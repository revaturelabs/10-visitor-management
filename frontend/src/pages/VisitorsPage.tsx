import { useState } from 'react';
import {
  Box,
  TextField,
  MenuItem,
  InputAdornment,
} from '@mui/material';
import SearchIcon from '@mui/icons-material/Search';
import PageHeader from '../components/layout/PageHeader';
import VisitorList from '../components/visitors/VisitorList';
import { useVisitorList } from '../hooks/useVisitors';
import { useAuth } from '../context/AuthContext';
import { VISITOR_STATUSES } from '../utils/constants';

export default function VisitorsPage() {
  const { currentUser } = useAuth();
  const [page, setPage] = useState(1);
  const [limit, setLimit] = useState(10);
  const [status, setStatus] = useState('');
  const [date, setDate] = useState('');
  const [search, setSearch] = useState('');

  const { data, total, loading, error } = useVisitorList({
    page,
    limit,
    status: status || undefined,
    date: date || undefined,
    search: search || undefined,
  });

  const canRegister = currentUser?.role === 'admin' || currentUser?.role === 'receptionist';

  return (
    <>
      <PageHeader
        title="Visitor Log"
        actionLabel={canRegister ? 'Register Visitor' : undefined}
        actionPath={canRegister ? '/visitors/new' : undefined}
      />
      <Box sx={{ display: 'flex', gap: 2, mb: 2, flexWrap: 'wrap' }}>
        <TextField
          size="small"
          placeholder="Search by name/company..."
          value={search}
          onChange={(e) => { setSearch(e.target.value); setPage(1); }}
          InputProps={{
            startAdornment: (
              <InputAdornment position="start">
                <SearchIcon />
              </InputAdornment>
            ),
          }}
          sx={{ minWidth: 250 }}
        />
        <TextField
          select
          size="small"
          label="Status"
          value={status}
          onChange={(e) => { setStatus(e.target.value); setPage(1); }}
          sx={{ minWidth: 150 }}
        >
          <MenuItem value="">All</MenuItem>
          {VISITOR_STATUSES.map((s) => (
            <MenuItem key={s.value} value={s.value}>
              {s.label}
            </MenuItem>
          ))}
        </TextField>
        <TextField
          size="small"
          label="Expected Date"
          type="date"
          value={date}
          onChange={(e) => { setDate(e.target.value); setPage(1); }}
          InputLabelProps={{ shrink: true }}
          sx={{ minWidth: 180 }}
        />
      </Box>
      <VisitorList
        data={data}
        total={total}
        page={page}
        limit={limit}
        loading={loading}
        error={error}
        onPageChange={setPage}
        onLimitChange={(l) => { setLimit(l); setPage(1); }}
      />
    </>
  );
}
