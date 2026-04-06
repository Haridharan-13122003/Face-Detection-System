// static/js/main.js

document.addEventListener('DOMContentLoaded', () => {
    console.log('Face Detection App initialized.');

    // Auto-dismiss flash messages after 5 seconds
    const alerts = document.querySelectorAll('.alert');
    if (alerts.length > 0) {
        setTimeout(() => {
            alerts.forEach(alert => {
                alert.style.opacity = '0';
                setTimeout(() => alert.remove(), 500); // 500ms fade transition
            });
        }, 5000);
    }
});
