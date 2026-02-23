/**
 * Utility functions for form validation
 */

/**
 * Validate email format
 * @param {string} email - Email address to validate
 * @returns {boolean} - True if valid email format
 */
export const validateEmail = (email) => {
  const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/
  return emailRegex.test(email)
}

/**
 * Validate phone number (10 digits)
 * @param {string} phone - Phone number to validate
 * @returns {boolean} - True if valid phone format
 */
export const validatePhone = (phone) => {
  const phoneRegex = /^[0-9]{10}$/
  return phoneRegex.test(phone.replace(/[\s-]/g, ''))
}

/**
 * Validate password strength
 * @param {string} password - Password to validate
 * @returns {object} - Object with isValid and errors array
 */
export const validatePassword = (password) => {
  const errors = []
  
  if (password.length < 6) {
    errors.push('Password must be at least 6 characters long')
  }
  
  if (!/[A-Z]/.test(password)) {
    errors.push('Password must contain at least one uppercase letter')
  }
  
  if (!/[a-z]/.test(password)) {
    errors.push('Password must contain at least one lowercase letter')
  }
  
  if (!/[0-9]/.test(password)) {
    errors.push('Password must contain at least one number')
  }
  
  return {
    isValid: errors.length === 0,
    errors
  }
}

/**
 * Validate username
 * @param {string} username - Username to validate
 * @returns {boolean} - True if valid username
 */
export const validateUsername = (username) => {
  const usernameRegex = /^[a-zA-Z0-9_]{3,20}$/
  return usernameRegex.test(username)
}

/**
 * Validate age
 * @param {number} age - Age to validate
 * @returns {boolean} - True if valid age (1-120)
 */
export const validateAge = (age) => {
  const ageNum = parseInt(age)
  return ageNum >= 1 && ageNum <= 120
}

/**
 * Validate name (first name or last name)
 * @param {string} name - Name to validate
 * @returns {boolean} - True if valid name
 */
export const validateName = (name) => {
  const nameRegex = /^[a-zA-Z\s'-]{2,50}$/
  return nameRegex.test(name)
}

/**
 * Validate date format (YYYY-MM-DD)
 * @param {string} date - Date string to validate
 * @returns {boolean} - True if valid date format
 */
export const validateDate = (date) => {
  const dateRegex = /^\d{4}-\d{2}-\d{2}$/
  if (!dateRegex.test(date)) return false
  
  const dateObj = new Date(date)
  return dateObj instanceof Date && !isNaN(dateObj)
}

/**
 * Validate time format (HH:MM)
 * @param {string} time - Time string to validate
 * @returns {boolean} - True if valid time format
 */
export const validateTime = (time) => {
  const timeRegex = /^([01]?[0-9]|2[0-3]):[0-5][0-9]$/
  return timeRegex.test(time)
}

/**
 * Validate that a date is in the future
 * @param {string} date - Date string (YYYY-MM-DD)
 * @returns {boolean} - True if date is in the future
 */
export const isFutureDate = (date) => {
  const today = new Date()
  today.setHours(0, 0, 0, 0)
  const inputDate = new Date(date)
  return inputDate >= today
}

/**
 * Validate that a date is within range
 * @param {string} date - Date string (YYYY-MM-DD)
 * @param {number} minDays - Minimum days from today
 * @param {number} maxDays - Maximum days from today
 * @returns {boolean} - True if date is within range
 */
export const isDateInRange = (date, minDays = 0, maxDays = 365) => {
  const today = new Date()
  today.setHours(0, 0, 0, 0)
  
  const minDate = new Date(today)
  minDate.setDate(minDate.getDate() + minDays)
  
  const maxDate = new Date(today)
  maxDate.setDate(maxDate.getDate() + maxDays)
  
  const inputDate = new Date(date)
  
  return inputDate >= minDate && inputDate <= maxDate
}

/**
 * Validate required field
 * @param {any} value - Value to validate
 * @returns {boolean} - True if value is not empty
 */
export const isRequired = (value) => {
  if (typeof value === 'string') {
    return value.trim().length > 0
  }
  return value !== null && value !== undefined && value !== ''
}

/**
 * Validate minimum length
 * @param {string} value - String to validate
 * @param {number} minLength - Minimum length
 * @returns {boolean} - True if meets minimum length
 */
export const hasMinLength = (value, minLength) => {
  return value.length >= minLength
}

/**
 * Validate maximum length
 * @param {string} value - String to validate
 * @param {number} maxLength - Maximum length
 * @returns {boolean} - True if within maximum length
 */
export const hasMaxLength = (value, maxLength) => {
  return value.length <= maxLength
}

/**
 * Validate numeric value
 * @param {any} value - Value to validate
 * @returns {boolean} - True if value is numeric
 */
export const isNumeric = (value) => {
  return !isNaN(parseFloat(value)) && isFinite(value)
}

/**
 * Validate that value is within numeric range
 * @param {number} value - Number to validate
 * @param {number} min - Minimum value
 * @param {number} max - Maximum value
 * @returns {boolean} - True if within range
 */
export const isInRange = (value, min, max) => {
  const num = parseFloat(value)
  return num >= min && num <= max
}

/**
 * Validate specialization/department name
 * @param {string} specialization - Specialization to validate
 * @returns {boolean} - True if valid specialization
 */
export const validateSpecialization = (specialization) => {
  const validSpecializations = [
    'Cardiology',
    'Dermatology',
    'Neurology',
    'Orthopedics',
    'Pediatrics',
    'Psychiatry',
    'General Medicine',
    'Surgery',
    'Gynecology',
    'ENT',
    'Ophthalmology',
    'Radiology'
  ]
  return validSpecializations.includes(specialization)
}

/**
 * Validate complete form
 * @param {object} formData - Form data object
 * @param {object} rules - Validation rules object
 * @returns {object} - Object with isValid and errors
 */
export const validateForm = (formData, rules) => {
  const errors = {}
  let isValid = true
  
  for (const field in rules) {
    const fieldRules = rules[field]
    const value = formData[field]
    
    if (fieldRules.required && !isRequired(value)) {
      errors[field] = `${field} is required`
      isValid = false
      continue
    }
    
    if (fieldRules.email && !validateEmail(value)) {
      errors[field] = 'Invalid email format'
      isValid = false
    }
    
    if (fieldRules.phone && !validatePhone(value)) {
      errors[field] = 'Invalid phone number format'
      isValid = false
    }
    
    if (fieldRules.minLength && !hasMinLength(value, fieldRules.minLength)) {
      errors[field] = `Must be at least ${fieldRules.minLength} characters`
      isValid = false
    }
    
    if (fieldRules.maxLength && !hasMaxLength(value, fieldRules.maxLength)) {
      errors[field] = `Must be less than ${fieldRules.maxLength} characters`
      isValid = false
    }
    
    if (fieldRules.min && !isInRange(value, fieldRules.min, Infinity)) {
      errors[field] = `Must be at least ${fieldRules.min}`
      isValid = false
    }
    
    if (fieldRules.max && !isInRange(value, -Infinity, fieldRules.max)) {
      errors[field] = `Must be at most ${fieldRules.max}`
      isValid = false
    }
  }
  
  return { isValid, errors }
}

export default {
  validateEmail,
  validatePhone,
  validatePassword,
  validateUsername,
  validateAge,
  validateName,
  validateDate,
  validateTime,
  isFutureDate,
  isDateInRange,
  isRequired,
  hasMinLength,
  hasMaxLength,
  isNumeric,
  isInRange,
  validateSpecialization,
  validateForm
}