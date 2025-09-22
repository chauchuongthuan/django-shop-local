document.addEventListener('DOMContentLoaded', function() {
    document.getElementById('chatgpt').addEventListener('click', function() {
        document.getElementById('chatGptModal').classList.remove('hidden');
    });

    document.getElementById('closeModal').addEventListener('click', function() {
        const chatGptModal = document.getElementById('chatGptModal');
        const loadingMessage = document.getElementById('loadingMessage');
        const answerMessage = document.getElementById('answerMessage');
        const form = document.getElementById('chatForm');

        chatGptModal.classList.add('hidden');
        loadingMessage.classList.add('hidden');
        answerMessage.classList.add('hidden');
        form.classList.remove('hidden')
    });

    document.getElementById('chatGptModal').addEventListener('click', function(e) {
        const form = document.getElementById('chatForm');
        if (e.target === this) {
            this.classList.add('hidden');
            form.classList.remove('hidden');
        }
    });

    document.querySelectorAll('.btnPromt').forEach(button => {
        button.addEventListener('click', function(event) {
            const promptTextValue = this.getAttribute('data-value-prompt');
            document.getElementById('promptText').value = promptTextValue;
        });
    });
    
    document.getElementById('chatForm').addEventListener('submit', function(event) {
        event.preventDefault();
    
        const loadingMessage = document.getElementById('loadingMessage');
        const answerMessage = document.getElementById('answerMessage');
        const form = this; 
    
        loadingMessage.classList.remove('hidden'); 
        answerMessage.classList.add('hidden'); 
        form.classList.add('hidden'); 
    
        const formData = new FormData(form);
    
        fetch(form.action, {
            method: 'POST',
            body: formData,
            headers: {
                'X-Requested-With': 'XMLHttpRequest'
            }
        })
        .then(response => response.json())
        .then(data => {
            loadingMessage.classList.add('hidden'); 
    
            if (data.status) {
                document.getElementById('question').value = data.data.question; 
                document.getElementById('prompt').value = data.data.prompt;
                document.getElementById('answer').value = data.data.content;
    
                answerMessage.classList.remove('hidden'); 
            } else {
                answerMessage.innerHTML = "Có lỗi xảy ra. Vui lòng thử lại.";
                answerMessage.classList.remove('hidden');
            }
        })
        .catch(error => {
            loadingMessage.classList.add('hidden'); 
            answerMessage.innerHTML = "Có lỗi xảy ra. Vui lòng thử lại.";
            answerMessage.classList.remove('hidden');
            console.error("Error:", error);
        });
    });
});
