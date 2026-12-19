function labelLessonsMenu() {
  document.querySelectorAll("button, a, [role='button']").forEach((element) => {
    if (/\bstart learning\b/i.test(element.textContent || "")) {
      element.textContent = element.textContent.replace(/start learning/gi, "Lessons");
    }

    for (const attribute of ["aria-label", "title"]) {
      const value = element.getAttribute(attribute);
      if (value && /\bstart learning\b/i.test(value)) {
        element.setAttribute(attribute, value.replace(/start learning/gi, "Lessons"));
      }
    }
  });

  document.querySelectorAll(".sidebar-title").forEach((element) => {
    if (/\bstart learning\b/i.test(element.textContent || "")) {
      element.textContent = "Lessons";
    }
  });
}

document.addEventListener("DOMContentLoaded", labelLessonsMenu);
document.addEventListener("turbo:load", labelLessonsMenu);
new MutationObserver(labelLessonsMenu).observe(document.documentElement, {
  childList: true,
  subtree: true,
});
