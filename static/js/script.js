document.addEventListener('DOMContentLoaded', () => {
    // Fetch all documents (optional AJAX implementation)
    const docForm = document.getElementById('docForm');
    if(docForm){
        docForm.addEventListener('submit', async (e) => {
            e.preventDefault();
            const formData = new FormData(docForm);
            const userId = docForm.dataset.userid;
            const response = await fetch(`/add_document/${userId}`, {
                method: 'POST',
                body: formData
            });
            if(response.redirected){
                window.location.href = response.url;
            }
        });
    }
});