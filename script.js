document.addEventListener('DOMContentLoaded', () => {
    const buttons = document.querySelectorAll('.lang-btn');

    function setLang(lang) {
        document.querySelectorAll('[data-lang]').forEach(el => el.classList.remove('active'));
        const content = document.querySelector(`[data-lang="${lang}"]`);
        if (content) {
            content.classList.add('active');
        }
        document.documentElement.lang = lang === 'zh' ? 'zh-TW' : lang;
    }

    buttons.forEach(btn => {
        btn.addEventListener('click', (e) => {
            const lang = e.currentTarget.getAttribute('data-lang-code');

            buttons.forEach(b => b.classList.remove('active'));
            e.currentTarget.classList.add('active');

            setLang(lang);
        });
    });
});
