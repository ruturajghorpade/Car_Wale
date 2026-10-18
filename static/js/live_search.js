document.addEventListener("DOMContentLoaded", function () {

    const input = document.querySelector(".search-input");

    if (!input) return;

    // Create suggestion box
    const suggestionBox = document.createElement("div");
    suggestionBox.className = "search-suggestions";
    input.parentElement.appendChild(suggestionBox);

    let debounceTimer;

    input.addEventListener("keyup", function () {
        const query = this.value.trim();

        clearTimeout(debounceTimer);

        if (query.length < 2) {
            suggestionBox.innerHTML = "";
            suggestionBox.style.display = "none";
            return;
        }

        // Debounce: wait 300ms before fetching
        debounceTimer = setTimeout(() => {
            fetch(`/search-suggestions/?q=${encodeURIComponent(query)}`)
                .then(res => res.json())
                .then(data => {
                    suggestionBox.innerHTML = "";

                    if (data.length === 0) {
                        suggestionBox.style.display = "none";
                        return;
                    }

                    data.forEach(item => {
                        const div = document.createElement("div");
                        div.className = "suggestion-item";
                        div.innerText = item;

                        div.onclick = () => {
                            input.value = item;
                            suggestionBox.innerHTML = "";
                            suggestionBox.style.display = "none";
                            // Submit the parent form
                            input.closest("form").submit();
                        };

                        suggestionBox.appendChild(div);
                    });

                    suggestionBox.style.display = "block";
                })
                .catch(() => {
                    suggestionBox.style.display = "none";
                });
        }, 300);
    });

    // Close on outside click
    document.addEventListener("click", (e) => {
        if (!input.contains(e.target) && !suggestionBox.contains(e.target)) {
            suggestionBox.style.display = "none";
        }
    });
});
