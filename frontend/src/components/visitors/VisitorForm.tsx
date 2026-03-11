import { useForm, Controller } from 'react-hook-form';
import { zodResolver } from '@hookform/resolvers/zod';
import { z } from 'zod';
import {
  Box,
  TextField,
  MenuItem,
  Button,
  CircularProgress,
  Alert,
} from '@mui/material';
import { VISITOR_PURPOSES } from '../../utils/constants';

const visitorSchema = z.object({
  name: z.string().min(1, 'Name is required').max(200),
  email: z.string().email('Invalid email address'),
  phone: z.string().min(1, 'Phone is required').max(20),
  company: z.string().min(1, 'Company is required').max(200),
  purpose: z.string().min(1, 'Purpose is required'),
  host_name: z.string().min(1, 'Host name is required').max(200),
  host_department: z.string().min(1, 'Host department is required').max(200),
  expected_date: z.string().min(1, 'Expected date is required'),
});

type VisitorFormData = z.infer<typeof visitorSchema>;

interface VisitorFormProps {
  onSubmit: (data: VisitorFormData) => Promise<void>;
  loading: boolean;
  error: string | null;
}

export default function VisitorForm({ onSubmit, loading, error }: VisitorFormProps) {
  const {
    control,
    handleSubmit,
    formState: { errors },
  } = useForm<VisitorFormData>({
    resolver: zodResolver(visitorSchema),
    defaultValues: {
      name: '',
      email: '',
      phone: '',
      company: '',
      purpose: '',
      host_name: '',
      host_department: '',
      expected_date: '',
    },
  });

  return (
    <Box component="form" onSubmit={handleSubmit(onSubmit)} sx={{ maxWidth: 600 }}>
      {error && (
        <Alert severity="error" sx={{ mb: 2 }}>
          {error}
        </Alert>
      )}

      <Controller
        name="name"
        control={control}
        render={({ field }) => (
          <TextField
            {...field}
            label="Visitor Name"
            fullWidth
            margin="normal"
            error={!!errors.name}
            helperText={errors.name?.message}
          />
        )}
      />

      <Controller
        name="email"
        control={control}
        render={({ field }) => (
          <TextField
            {...field}
            label="Email"
            type="email"
            fullWidth
            margin="normal"
            error={!!errors.email}
            helperText={errors.email?.message}
          />
        )}
      />

      <Controller
        name="phone"
        control={control}
        render={({ field }) => (
          <TextField
            {...field}
            label="Phone"
            fullWidth
            margin="normal"
            error={!!errors.phone}
            helperText={errors.phone?.message}
          />
        )}
      />

      <Controller
        name="company"
        control={control}
        render={({ field }) => (
          <TextField
            {...field}
            label="Company"
            fullWidth
            margin="normal"
            error={!!errors.company}
            helperText={errors.company?.message}
          />
        )}
      />

      <Controller
        name="purpose"
        control={control}
        render={({ field }) => (
          <TextField
            {...field}
            select
            label="Purpose"
            fullWidth
            margin="normal"
            error={!!errors.purpose}
            helperText={errors.purpose?.message}
          >
            {VISITOR_PURPOSES.map((p) => (
              <MenuItem key={p.value} value={p.value}>
                {p.label}
              </MenuItem>
            ))}
          </TextField>
        )}
      />

      <Controller
        name="host_name"
        control={control}
        render={({ field }) => (
          <TextField
            {...field}
            label="Host Name"
            fullWidth
            margin="normal"
            error={!!errors.host_name}
            helperText={errors.host_name?.message}
          />
        )}
      />

      <Controller
        name="host_department"
        control={control}
        render={({ field }) => (
          <TextField
            {...field}
            label="Host Department"
            fullWidth
            margin="normal"
            error={!!errors.host_department}
            helperText={errors.host_department?.message}
          />
        )}
      />

      <Controller
        name="expected_date"
        control={control}
        render={({ field }) => (
          <TextField
            {...field}
            label="Expected Date"
            type="date"
            fullWidth
            margin="normal"
            InputLabelProps={{ shrink: true }}
            error={!!errors.expected_date}
            helperText={errors.expected_date?.message}
          />
        )}
      />

      <Button
        type="submit"
        variant="contained"
        sx={{ mt: 2 }}
        disabled={loading}
        startIcon={loading ? <CircularProgress size={20} /> : null}
      >
        {loading ? 'Registering...' : 'Register Visitor'}
      </Button>
    </Box>
  );
}
