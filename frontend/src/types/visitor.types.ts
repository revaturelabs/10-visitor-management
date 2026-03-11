export interface Visitor {
  _id: string;
  visitor_id: string;
  name: string;
  email: string;
  phone: string;
  company: string;
  purpose: string;
  host_name: string;
  host_department: string;
  expected_date: string;
  status: string;
  check_in_time: string | null;
  check_out_time: string | null;
  created_by: string;
  created_by_name: string;
  version: number;
  created_at: string;
  updated_at: string;
}

export interface VisitorCreatePayload {
  name: string;
  email: string;
  phone: string;
  company: string;
  purpose: string;
  host_name: string;
  host_department: string;
  expected_date: string;
}

export interface VisitorUpdatePayload {
  name?: string;
  email?: string;
  phone?: string;
  company?: string;
  purpose?: string;
  host_name?: string;
  host_department?: string;
  expected_date?: string;
  status?: string;
  version: number;
}

export interface VisitorListParams {
  page?: number;
  limit?: number;
  status?: string;
  date?: string;
  host?: string;
  search?: string;
}

export interface PaginatedResponse<T> {
  success: boolean;
  data: T[];
  pagination: {
    total: number;
    page: number;
    limit: number;
  };
}

export interface ApiResponse<T> {
  success: boolean;
  data: T;
  message: string;
}
