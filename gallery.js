const gallery = document.getElementById("gallery");
const lightbox = document.getElementById("lightbox");
const lightboxImg = document.getElementById("lightbox-img");
const closeBtn = document.getElementById("closeBtn");

const MAX_IMAGES = 80;  // add as many images as you want

for(let i = 1; i <= MAX_IMAGES; i++){
    const img = new Image();
    img.src = `images/img${i}.jpg`;
    img.className = "masonry-item";

    img.onerror = () => img.remove();

    img.onclick = () => {
        lightbox.style.display = "flex";
        lightboxImg.src = img.src;
    };

    gallery.appendChild(img);
}

// close on X click
closeBtn.onclick = () => {
    lightbox.style.display = "none";
};

// close on outside click
lightbox.onclick = (e) => {
    if(e.target !== lightboxImg){
        lightbox.style.display = "none";
    }
};
