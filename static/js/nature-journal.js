
// =====================================
// PASSWORD VISIBILITY TOGGLE
// =====================================

document.addEventListener("DOMContentLoaded", function () {

    const toggleButtons = document.querySelectorAll("[data-password-toggle]");

    toggleButtons.forEach(function (button) {

        button.addEventListener("click", function () {

            const fieldId = button.getAttribute("data-password-toggle");
            const passwordField = document.getElementById(fieldId);

            if (!passwordField) return;

            if (passwordField.type === "password") {

                passwordField.type = "text";
                button.classList.add("is-visible");
                button.setAttribute("aria-label", "Hide password");

            } else {

                passwordField.type = "password";
                button.classList.remove("is-visible");
                button.setAttribute("aria-label", "Show password");

            }

        });

    });

});


// =========================================
// COMMUNITY COMMENT EMOJI PICKER
// =========================================

document.addEventListener("click", function (event) {

    const emojiButton = event.target.closest("[data-emoji]");

    if (!emojiButton) {
        return;
    }

    const commentForm = emojiButton.closest(".community-comment-form");

    if (!commentForm) {
        return;
    }

    const textarea = commentForm.querySelector(
        'textarea[name="content"]'
    );

    if (!textarea) {
        return;
    }

    const emoji = emojiButton.dataset.emoji;

    const start = textarea.selectionStart;
    const end = textarea.selectionEnd;

    textarea.value =
        textarea.value.slice(0, start) +
        emoji +
        textarea.value.slice(end);

    textarea.focus();

    const cursorPosition = start + emoji.length;

    textarea.setSelectionRange(
        cursorPosition,
        cursorPosition
    );

    textarea.dispatchEvent(
        new Event("input", {
            bubbles: true
        })
    );

    // Close emoji picker after selecting an emoji

    const emojiPicker = emojiButton.closest(
        ".comment-emoji-picker"
    );

    if (emojiPicker) {
        emojiPicker.open = false;
    }

});


// ==========================================
// COMMUNITY AJAX - LIKE AND SAVE
// ==========================================

document.addEventListener('submit', async function (event) {

    const form = event.target;

    // Handle Like and Save forms only.

    if (
        !form.matches('.community-like-form') &&
        !form.matches('.community-save-form')
    ) {
        return;
    }

    event.preventDefault();

    const button = form.querySelector('button[type="submit"]');

    if (!button || button.disabled) {
        return;
    }

    button.disabled = true;

    try {

        const response = await fetch(form.action, {
            method: 'POST',
            body: new FormData(form),
            headers: {
                'X-Requested-With': 'XMLHttpRequest'
            },
            credentials: 'same-origin'
        });

        if (!response.ok) {
            throw new Error('Request failed');
        }

        const data = await response.json();


        // ==================================
        // LIKE BUTTON
        // ==================================

        if (form.matches('.community-like-form')) {

            const likeGroup = form.closest(
                '.community-like-group'
            );

            const likeNumber = likeGroup.querySelector(
                '.like-number'
            );

            const likeLabel = likeGroup.querySelector(
                '.like-label'
            );

            likeNumber.textContent = data.total_likes;

            likeLabel.textContent =
                data.total_likes === 1 ? 'Like' : 'Likes';

            button.classList.toggle(
                'liked',
                data.liked
            );

            const label = data.liked ? 'Unlike' : 'Like';

            button.setAttribute('aria-label', label);
            button.setAttribute('title', label);

        }


        // ==================================
        // SAVE BUTTON
        // ==================================

        if (form.matches('.community-save-form')) {

            button.classList.toggle(
                'saved',
                data.saved
            );

            const label = data.saved
                ? 'Remove from Wishlist'
                : 'Save to Wishlist';

            button.setAttribute('aria-label', label);
            button.setAttribute('title', label);

        }

    } catch (error) {

        console.error(
            'Community action error:',
            error
        );

        // Normal form submission fallback.

        form.submit();

        return;

    } finally {

        button.disabled = false;

    }

});


/* ==========================================
   NATURE STORY EXPERIENCE EMOJI PICKER
========================================== */

document.addEventListener("DOMContentLoaded", function () {

    const emojiToggle = document.getElementById("experienceEmojiToggle");
    const emojiPicker = document.getElementById("experienceEmojiPicker");

    const experienceField =
        document.getElementById("id_experience") ||
        document.querySelector('[name="experience"]');

    if (!emojiToggle || !emojiPicker || !experienceField) {
        console.log("Emoji picker: Required elements not found.");
        return;
    }

    console.log("Nature Story Emoji Picker initialized.");

    // OPEN / CLOSE EMOJI PICKER
    emojiToggle.addEventListener("click", function () {

        emojiPicker.hidden = !emojiPicker.hidden;

        emojiToggle.setAttribute(
            "aria-expanded",
            String(!emojiPicker.hidden)
        );

    });

    // INSERT SELECTED EMOJI
    emojiPicker.querySelectorAll("[data-emoji]").forEach(function (button) {

        button.addEventListener("click", function () {

            const emoji = button.getAttribute("data-emoji");

            const start = experienceField.selectionStart;
            const end = experienceField.selectionEnd;

            const currentText = experienceField.value;

            experienceField.value =
                currentText.substring(0, start) +
                emoji +
                currentText.substring(end);

            const cursorPosition = start + emoji.length;

            experienceField.focus();

            experienceField.setSelectionRange(
                cursorPosition,
                cursorPosition
            );

            experienceField.dispatchEvent(
                new Event("input", { bubbles: true })
            );

        });

    });

});

/* ==========================================
   AUTOMATIC STORY IMAGE ORIENTATION
   Horizontal = Original Cover
   Vertical = Full Image + Blur Background
========================================== */

document.addEventListener("DOMContentLoaded", function () {

    const imageContainers = document.querySelectorAll(
        ".contribution-image, .wishlist-image, .community-post-image"
    );

    imageContainers.forEach(function (container) {

        const image = container.querySelector("img");

        if (!image) return;

        function detectImageOrientation() {

            const imageWidth = image.naturalWidth;
            const imageHeight = image.naturalHeight;

            if (!imageWidth || !imageHeight) return;

            // Remove previous orientation classes.

            container.classList.remove(
                "portrait-image",
                "landscape-image",
                "square-image"
            );

            // Vertical image.

            if (imageHeight > imageWidth) {

                container.classList.add("portrait-image");

            }

            // Horizontal image.

            else if (imageWidth > imageHeight) {

                container.classList.add("landscape-image");

            }

            // Square image.

            else {

                container.classList.add("square-image");

            }

        }

        // Detect immediately if image is already loaded.

        if (image.complete) {

            detectImageOrientation();

        } else {

            image.addEventListener(
                "load",
                detectImageOrientation
            );

        }

    });

});

/* ==========================================
   MY CONTRIBUTIONS - READ MORE / READ LESS
========================================== */

document.addEventListener("DOMContentLoaded", function () {

    const experienceWrappers = document.querySelectorAll(
        ".contribution-experience-wrapper"
    );

    experienceWrappers.forEach(function (wrapper) {

        const experience = wrapper.querySelector(
            ".contribution-experience"
        );

        const button = wrapper.querySelector(
            ".contribution-read-more"
        );

        if (!experience || !button) return;

        // Check whether the experience exceeds 3 lines
        if (experience.scrollHeight > experience.clientHeight + 2) {
            button.hidden = false;
        }

        button.addEventListener("click", function () {

            const isExpanded = experience.classList.toggle("expanded");

            if (isExpanded) {
                button.textContent = "Read Less";
            } else {
                button.textContent = "Read More";
            }

        });

    });

});

/* ==========================================
   NATURE COMMUNITY - READ MORE / READ LESS
========================================== */

document.addEventListener("DOMContentLoaded", function () {

    const wrappers = document.querySelectorAll(
        ".community-experience-wrapper"
    );

    wrappers.forEach(function (wrapper) {

        const experience = wrapper.querySelector(
            ".community-post-experience"
        );

        const button = wrapper.querySelector(
            ".community-read-more"
        );

        if (!experience || !button) return;

        // Check whether the original text exceeds 3 lines
        if (experience.scrollHeight > experience.clientHeight + 2) {
            button.hidden = false;
        }

        button.addEventListener("click", function () {

            const isExpanded = experience.classList.toggle("expanded");

            button.textContent = isExpanded
                ? "Read Less"
                : "Read More";

        });

    });

});
