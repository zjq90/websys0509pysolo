import request from './index'

export const getTopicProposals = (params) => request.get('/topic-proposals', { params })
export const getTopicProposal = (id) => request.get(`/topic-proposals/${id}`)
export const createTopicProposal = (data, userId) => request.post('/topic-proposals', data, { params: { user_id: userId } })
export const updateTopicProposal = (id, data) => request.put(`/topic-proposals/${id}`, data)
export const reviewTopicProposal = (id, data, reviewer) => request.put(`/topic-proposals/${id}/review`, data, { params: { reviewer } })
export const deleteTopicProposal = (id) => request.delete(`/topic-proposals/${id}`)
