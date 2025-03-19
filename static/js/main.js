// Main JavaScript functionality for CardioVision.AI

document.addEventListener('DOMContentLoaded', function() {
    // Initialize image preview for patient form
    initializeImagePreview();
    
    // Initialize form validation
    initializeFormValidation();
    
    // Initialize any tooltips
    initializeTooltips();
});

// Initialize image preview functionality
function initializeImagePreview() {
    const fileInput = document.getElementById('mri-image-upload');
    const previewContainer = document.getElementById('image-preview-container');
    
    if (fileInput && previewContainer) {
        fileInput.addEventListener('change', function(e) {
            // Clear previous preview
            previewContainer.innerHTML = '';
            
            const file = e.target.files[0];
            if (!file) return;
            
            // Check if file is an image
            if (!file.type.match('image.*')) {
                previewContainer.innerHTML = '<div class="alert alert-danger">Please select an image file.</div>';
                return;
            }
            
            // Create preview
            const reader = new FileReader();
            reader.onload = function(e) {
                const img = document.createElement('img');
                img.src = e.target.result;
                img.className = 'img-fluid image-preview';
                img.alt = 'MRI Image Preview';
                
                previewContainer.appendChild(img);
                
                // Add file info
                const fileInfo = document.createElement('div');
                fileInfo.className = 'mt-2 text-muted small';
                fileInfo.textContent = `File: ${file.name} (${formatFileSize(file.size)})`;
                previewContainer.appendChild(fileInfo);
            };
            
            reader.readAsDataURL(file);
        });
    }
}

// Format file size in human-readable format
function formatFileSize(bytes) {
    if (bytes === 0) return '0 Bytes';
    
    const k = 1024;
    const sizes = ['Bytes', 'KB', 'MB', 'GB'];
    const i = Math.floor(Math.log(bytes) / Math.log(k));
    
    return parseFloat((bytes / Math.pow(k, i)).toFixed(2)) + ' ' + sizes[i];
}

// Initialize form validation
function initializeFormValidation() {
    const patientForm = document.getElementById('patient-form');
    
    if (patientForm) {
        patientForm.addEventListener('submit', function(e) {
            if (!this.checkValidity()) {
                e.preventDefault();
                e.stopPropagation();
            }
            
            this.classList.add('was-validated');
            
            // Check if MRI image is provided
            const fileInput = document.getElementById('mri-image-upload');
            if (fileInput && fileInput.files.length === 0) {
                e.preventDefault();
                
                // Show error message
                const errorContainer = document.getElementById('mri-error');
                if (errorContainer) {
                    errorContainer.textContent = 'Please select an MRI image.';
                    errorContainer.style.display = 'block';
                }
            }
        });
    }
}

// Initialize Bootstrap tooltips
function initializeTooltips() {
    var tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    var tooltipList = tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });
}

// Function to handle logout confirmation
function confirmLogout() {
    if (confirm('Are you sure you want to log out?')) {
        window.location.href = '/logout';
    }
}

// Function to print the medical report
function printReport() {
    window.print();
}
