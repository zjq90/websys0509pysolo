const BASE_URL = '/api'

export function request(url, method = 'GET', data = {}) {
  return new Promise((resolve, reject) => {
    const fetchUrl = method === 'GET' && data ? 
      `${BASE_URL}${url}?${new URLSearchParams(data).toString()}` : 
      `${BASE_URL}${url}`

    const options = {
      method,
      headers: {
        'Content-Type': 'application/json'
      }
    }

    if (method !== 'GET') {
      options.body = JSON.stringify(data)
    }

    fetch(fetchUrl, options)
      .then(res => res.json())
      .then(data => resolve(data))
      .catch(err => {
        alert('网络请求失败')
        reject(err)
      })
  })
}

export function showToast(title, icon = 'none') {
  if (icon === 'none') {
    alert(title)
  } else {
    alert(title)
  }
}

export function showModal(title, content, onConfirm) {
  if (confirm(`${title}\n${content}`)) {
    onConfirm && onConfirm()
  }
}

export function showLoading(title) {
  console.log(title)
}

export function hideLoading() {
  console.log('hide loading')
}

export function formatMoney(num) {
  if (num === undefined || num === null) return '0.00'
  return Number(num).toLocaleString('zh-CN', { minimumFractionDigits: 2, maximumFractionDigits: 2 })
}

export function formatPercent(num) {
  if (num === undefined || num === null) return '0.00%'
  return Number(num).toFixed(2) + '%'
}

export const LOAN_TYPE_MAP = {
  commercial: '商业贷款',
  fund: '公积金贷款',
  combination: '组合贷款'
}

export const REPAYMENT_METHOD_MAP = {
  equal_installment: '等额本息',
  equal_principal: '等额本金'
}

export const CYCLE_MAP = {
  monthly: '按月',
  quarterly: '按季',
  semi_annually: '按半年',
  annually: '按年'
}
