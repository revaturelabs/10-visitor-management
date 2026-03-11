import { useState, useEffect, useCallback } from 'react';
import { visitorsApi } from '../api/visitorsApi';
import { Visitor, VisitorListParams, VisitorCreatePayload, VisitorUpdatePayload } from '../types/visitor.types';

export function useVisitorList(params: VisitorListParams) {
  const [data, setData] = useState<Visitor[]>([]);
  const [total, setTotal] = useState(0);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const fetch = useCallback(async () => {
    setLoading(true);
    setError(null);
    try {
      const res = await visitorsApi.list(params);
      setData(res.data);
      setTotal(res.pagination.total);
    } catch (err: any) {
      setError(err.message || 'Failed to fetch visitors');
    } finally {
      setLoading(false);
    }
  }, [JSON.stringify(params)]);

  useEffect(() => {
    fetch();
  }, [fetch]);

  return { data, total, loading, error, refetch: fetch };
}

export function useVisitorDetail(id: string | undefined) {
  const [data, setData] = useState<Visitor | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const fetch = useCallback(async () => {
    if (!id) return;
    setLoading(true);
    setError(null);
    try {
      const res = await visitorsApi.getById(id);
      setData(res.data);
    } catch (err: any) {
      setError(err.message || 'Failed to fetch visitor');
    } finally {
      setLoading(false);
    }
  }, [id]);

  useEffect(() => {
    fetch();
  }, [fetch]);

  return { data, loading, error, refetch: fetch };
}

export function useRegisterVisitor() {
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [success, setSuccess] = useState(false);

  const mutate = async (payload: VisitorCreatePayload) => {
    setLoading(true);
    setError(null);
    setSuccess(false);
    try {
      await visitorsApi.register(payload);
      setSuccess(true);
    } catch (err: any) {
      setError(err.message || 'Failed to register visitor');
    } finally {
      setLoading(false);
    }
  };

  return { mutate, loading, error, success };
}

export function useUpdateVisitor() {
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [success, setSuccess] = useState(false);

  const mutate = async (id: string, payload: VisitorUpdatePayload) => {
    setLoading(true);
    setError(null);
    setSuccess(false);
    try {
      await visitorsApi.update(id, payload);
      setSuccess(true);
    } catch (err: any) {
      setError(err.message || 'Failed to update visitor');
    } finally {
      setLoading(false);
    }
  };

  return { mutate, loading, error, success };
}
