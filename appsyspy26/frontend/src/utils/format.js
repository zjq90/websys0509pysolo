export function formatMoney(amount, decimals = 2) {
  if (amount === null || amount === undefined) return '0.00'
  return Number(amount).toFixed(decimals)
}

export function formatDate(date, format = 'YYYY-MM-DD') {
  if (!date) return ''
  const d = new Date(date)
  const year = d.getFullYear()
  const month = String(d.getMonth() + 1).padStart(2, '0')
  const day = String(d.getDate()).padStart(2, '0')
  
  if (format === 'YYYY-MM-DD') {
    return `${year}-${month}-${day}`
  } else if (format === 'YYYY年MM月DD日') {
    return `${year}年${month}月${day}日`
  } else if (format === 'YYYY-MM') {
    return `${year}-${month}`
  }
  return `${year}-${month}-${day}`
}

export function formatDateTime(date) {
  if (!date) return ''
  const d = new Date(date)
  const year = d.getFullYear()
  const month = String(d.getMonth() + 1).padStart(2, '0')
  const day = String(d.getDate()).padStart(2, '0')
  const hour = String(d.getHours()).padStart(2, '0')
  const minute = String(d.getMinutes()).padStart(2, '0')
  return `${year}-${month}-${day} ${hour}:${minute}`
}

export function getDaysLeft(endDate) {
  if (!endDate) return 0
  const end = new Date(endDate)
  const now = new Date()
  now.setHours(0, 0, 0, 0)
  end.setHours(0, 0, 0, 0)
  const diff = end.getTime() - now.getTime()
  return Math.ceil(diff / (1000 * 60 * 60 * 24))
}

export function getStatusText(status) {
  const statusMap = {
    'unpaid': '未收',
    'partial': '部分收',
    'paid': '已收',
    'vacant': '空置',
    'rented': '已租',
    'pending': '待处理',
    'processing': '处理中',
    'completed': '已完成',
    'active': '有效',
    'expired': '已过期'
  }
  return statusMap[status] || status
}

export function getStatusClass(status) {
  return `status-${status}`
}

export function getPaymentCycleText(cycle) {
  const cycleMap = {
    'monthly': '月付',
    'quarterly': '季付',
    'half_yearly': '半年付',
    'yearly': '年付'
  }
  return cycleMap[cycle] || cycle
}

export function getPaymentMethodText(method) {
  const methodMap = {
    'wechat': '微信',
    'alipay': '支付宝',
    'bank': '银行卡',
    'cash': '现金'
  }
  return methodMap[method] || method
}

export function getUtilityTypeText(type) {
  const typeMap = {
    'water': '水费',
    'electricity': '电费',
    'gas': '燃气费'
  }
  return typeMap[type] || type
}

export function getMaintenanceCategoryText(category) {
  const categoryMap = {
    'appliance': '家电维修',
    'plumbing': '水电维修',
    'structure': '房屋结构',
    'furniture': '家具维修',
    'other': '其他'
  }
  return categoryMap[category] || category
}

export function getPriorityText(priority) {
  const priorityMap = {
    'low': '低',
    'normal': '普通',
    'high': '高',
    'urgent': '紧急'
  }
  return priorityMap[priority] || priority
}

export function getPriorityClass(priority) {
  const classMap = {
    'low': 'text-muted',
    'normal': 'text-primary',
    'high': 'text-warning',
    'urgent': 'text-danger'
  }
  return classMap[priority] || ''
}
