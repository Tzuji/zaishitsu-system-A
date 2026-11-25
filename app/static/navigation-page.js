const menuButtons = document.querySelectorAll(".menu-button");
const pages = document.querySelectorAll(".page");

menuButtons.forEach(button => {
    button.addEventListener("click", () => {

        const targetPage = button.dataset.page;

        // ページ切り替え
        pages.forEach(page => {
            page.hidden = (page.id !== targetPage);
        });

        // 選択中のメニューを変更
        menuButtons.forEach(menuButton => {
            menuButton.classList.toggle(
                "active",
                menuButton === button
            );
        });
    });
});
