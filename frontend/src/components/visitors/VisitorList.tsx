import {
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  Paper,
  IconButton,
  Tooltip,
  Typography,
  Skeleton,
  TablePagination,
} from '@mui/material';
import VisibilityIcon from '@mui/icons-material/Visibility';
import { useNavigate } from 'react-router-dom';
import { Visitor } from '../../types/visitor.types';
import StatusChip from '../common/StatusChip';
import ErrorAlert from '../common/ErrorAlert';
import { capitalize } from '../../utils/formatters';

interface VisitorListProps {
  data: Visitor[];
  total: number;
  page: number;
  limit: number;
  loading: boolean;
  error: string | null;
  onPageChange: (page: number) => void;
  onLimitChange: (limit: number) => void;
}

export default function VisitorList({
  data,
  total,
  page,
  limit,
  loading,
  error,
  onPageChange,
  onLimitChange,
}: VisitorListProps) {
  const navigate = useNavigate();

  if (error) return <ErrorAlert message={error} />;

  return (
    <Paper>
      <TableContainer>
        <Table>
          <TableHead>
            <TableRow>
              <TableCell>Visitor ID</TableCell>
              <TableCell>Name</TableCell>
              <TableCell>Company</TableCell>
              <TableCell>Purpose</TableCell>
              <TableCell>Host</TableCell>
              <TableCell>Expected Date</TableCell>
              <TableCell>Status</TableCell>
              <TableCell>Actions</TableCell>
            </TableRow>
          </TableHead>
          <TableBody>
            {loading
              ? Array.from({ length: 5 }).map((_, i) => (
                  <TableRow key={i}>
                    {Array.from({ length: 8 }).map((_, j) => (
                      <TableCell key={j}>
                        <Skeleton />
                      </TableCell>
                    ))}
                  </TableRow>
                ))
              : data.length === 0 ? (
                  <TableRow>
                    <TableCell colSpan={8} align="center">
                      <Typography color="text.secondary" sx={{ py: 3 }}>
                        No records found
                      </Typography>
                    </TableCell>
                  </TableRow>
                ) : (
                  data.map((visitor) => (
                    <TableRow key={visitor._id} hover>
                      <TableCell>{visitor.visitor_id}</TableCell>
                      <TableCell>{visitor.name}</TableCell>
                      <TableCell>{visitor.company}</TableCell>
                      <TableCell>{capitalize(visitor.purpose)}</TableCell>
                      <TableCell>{visitor.host_name}</TableCell>
                      <TableCell>{visitor.expected_date}</TableCell>
                      <TableCell>
                        <StatusChip status={visitor.status} />
                      </TableCell>
                      <TableCell>
                        <Tooltip title="View">
                          <IconButton
                            size="small"
                            onClick={() => navigate(`/visitors/${visitor._id}`)}
                          >
                            <VisibilityIcon />
                          </IconButton>
                        </Tooltip>
                      </TableCell>
                    </TableRow>
                  ))
                )}
          </TableBody>
        </Table>
      </TableContainer>
      <TablePagination
        component="div"
        count={total}
        page={page - 1}
        onPageChange={(_, newPage) => onPageChange(newPage + 1)}
        rowsPerPage={limit}
        onRowsPerPageChange={(e) => onLimitChange(parseInt(e.target.value, 10))}
        rowsPerPageOptions={[5, 10, 25]}
      />
    </Paper>
  );
}
