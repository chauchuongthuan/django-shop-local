const FormValidator = {
    validators: {
        required: (value) => value.trim() !== '' || 'Trường này không được để trống',
        email: (value) => /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(value) || 'Email không hợp lệ',
        phone: (value) => /^[0-9]{10,11}$/.test(value) || 'Số điện thoại không hợp lệ',
        password: (value) => value.length >= 6 || 'Mật khẩu phải có ít nhất 6 ký tự',
        confirmPassword: (value, password) => value === password || 'Xác nhận mật khẩu không khớp'
    },

    initialize: function(formId) {
        const form = document.getElementById(formId);
        if (!form) return;

        const inputs = form.querySelectorAll('input, select');
        inputs.forEach(input => {
            const validations = input.dataset.validate ? input.dataset.validate.split(' ') : [];
            validations.forEach(validation => {
                input.addEventListener('change', () => this.validateField(input, validation));
            });
        });

        form.addEventListener('submit', (e) => this.handleSubmit(e, form));
    },

    validateField: function(field, validationType) {
        const errorElement = this.getErrorElement(field);
        const validator = this.validators[validationType];
        
        if (validator) {
            // const result = validator(field.value);
            let result;
            if (validationType === 'confirmPassword') {
                const passwordField = document.querySelector('input[name="password"]');
                result = validator(field.value, passwordField.value);
            } else {
                result = validator(field.value);
            }

            if (result !== true) {
                this.showError(errorElement, result);
            } else {
                this.clearError(errorElement);
            }
        }
    },

    handleSubmit: function(e, form) {
        e.preventDefault();
        let isValid = true;

        const inputs = form.querySelectorAll('input, select');
        inputs.forEach(input => {
            const validations = input.dataset.validate ? input.dataset.validate.split(' ') : [];
            validations.forEach(validation => {
                // const result = this.validators[validation](input.value);
                let result;
                if (validation === 'confirmPassword') {
                    const passwordField = document.querySelector('input[name="password"]');
                    result = this.validators[validation](input.value, passwordField.value);
                } else {
                    result = this.validators[validation](input.value);
                }

                if (result !== true) {
                    isValid = false;
                    const errorElement = this.getErrorElement(input);
                    this.showError(errorElement, result);
                }
            });
        });

        if (isValid) {
            console.log('Form is valid, submitting...');
            form.submit();
        }
    },

    getErrorElement: function(field) {
        let errorElement = field.nextElementSibling;
        if (!errorElement || !errorElement.classList.contains('error-message')) {
            errorElement = document.createElement('span');
            errorElement.classList.add('error-message');
            field.parentNode.insertBefore(errorElement, field.nextSibling);
        }
        return errorElement;
    },

    showError: function(errorElement, message) {
        errorElement.textContent = message;
        errorElement.style.display = 'block';
        errorElement.style.color = 'red';
        errorElement.style.fontSize = '12px';
        errorElement.style.marginTop = '5px';
    },

    clearError: function(errorElement) {
        errorElement.textContent = '';
        errorElement.style.display = 'none';
    }
};

export default FormValidator;