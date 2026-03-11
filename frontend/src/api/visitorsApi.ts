import axiosInstance from './axiosInstance';
import { VisitorCreatePayload, VisitorUpdatePayload, VisitorListParams } from '../types/visitor.types';

export const visitorsApi = {
  register: async (payload: VisitorCreatePayload) => {
    const response = await axiosInstance.post('/api/v1/visitors', payload);
    return response.data;
  },

  list: async (params: VisitorListParams) => {
    const response = await axiosInstance.get('/api/v1/visitors', { params });
    return response.data;
  },

  getById: async (id: string) => {
    const response = await axiosInstance.get(`/api/v1/visitors/${id}`);
    return response.data;
  },

  update: async (id: string, payload: VisitorUpdatePayload) => {
    const response = await axiosInstance.put(`/api/v1/visitors/${id}`, payload);
    return response.data;
  },
};
