// Copy buttons: <button data-copy="id-of-element">
document.querySelectorAll("[data-copy]").forEach(function (button) {
  var label = button.querySelector("span:not(.pallet-icon)");
  var original = label ? label.textContent : "";
  button.addEventListener("click", function () {
    var source = document.getElementById(button.getAttribute("data-copy"));
    if (!source || !navigator.clipboard) return;
    navigator.clipboard.writeText(source.textContent).then(function () {
      if (label) label.textContent = "Copied";
      setTimeout(function () { if (label) label.textContent = original; }, 2000);
    });
  });
});
