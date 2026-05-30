import request from '../utils/request'

export const getProfile = (userId) => request.get(`/profile/${userId}`)
export const createProfile = (userId, data) => request.post(`/profile/${userId}`, data)
export const updateProfile = (userId, data) => request.put(`/profile/${userId}`, data)

export const getStudyAbroad = (userId) => request.get(`/profile/${userId}/study-abroad`)
export const createStudyAbroad = (userId, data) => request.post(`/profile/${userId}/study-abroad`, data)
export const updateStudyAbroad = (id, data) => request.put(`/profile/study-abroad/${id}`, data)
export const deleteStudyAbroad = (id) => request.delete(`/profile/study-abroad/${id}`)

export const getEducation = (userId) => request.get(`/profile/${userId}/education`)
export const createEducation = (userId, data) => request.post(`/profile/${userId}/education`, data)
export const updateEducation = (id, data) => request.put(`/profile/education/${id}`, data)
export const deleteEducation = (id) => request.delete(`/profile/education/${id}`)

export const getWorkExperience = (userId) => request.get(`/profile/${userId}/work-experience`)
export const createWorkExperience = (userId, data) => request.post(`/profile/${userId}/work-experience`, data)
export const updateWorkExperience = (id, data) => request.put(`/profile/work-experience/${id}`, data)
export const deleteWorkExperience = (id) => request.delete(`/profile/work-experience/${id}`)

export const getResearchProjects = (userId) => request.get(`/profile/${userId}/research-projects`)
export const createResearchProject = (userId, data) => request.post(`/profile/${userId}/research-projects`, data)
export const updateResearchProject = (id, data) => request.put(`/profile/research-projects/${id}`, data)
export const deleteResearchProject = (id) => request.delete(`/profile/research-projects/${id}`)
