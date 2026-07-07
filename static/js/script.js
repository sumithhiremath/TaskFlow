// Focus on input box when page loads
const taskInput = document.querySelector("input");

if (taskInput) {
    taskInput.focus();
}


// Delete confirmation
const deleteLinks = document.querySelectorAll('a[href^="/delete/"]');

deleteLinks.forEach(link => {

    link.addEventListener("click", function(event){

        const result = confirm("Are you sure you want to delete this task?");

        if(!result){

            event.preventDefault();

        }

    });

});