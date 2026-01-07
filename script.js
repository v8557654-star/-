document.addEventListener('DOMContentLoaded', () => {
    const world = document.querySelector('.world');

    for (let i = 0; i < 200; i++) {
        const block = document.createElement('div');
        block.classList.add('block');
        if (i < 100) {
            block.classList.add('sky');
        } else if (i < 150) {
            block.classList.add('grass');
        } else {
            block.classList.add('dirt');
        }
        world.appendChild(block);
    }

    const blocks = document.querySelectorAll('.block');
    blocks.forEach(block => {
        block.addEventListener('click', () => {
            if (block.classList.contains('grass')) {
                block.classList.remove('grass');
                block.classList.add('dirt');
            } else if (block.classList.contains('dirt')) {
                block.classList.remove('dirt');
                block.classList.add('stone');
            }
        });
    });
});
