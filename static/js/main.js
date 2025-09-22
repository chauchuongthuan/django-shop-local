import SliderManager from "./keen-slider-init.js";
import GsapManager from "./gsap-init.js";
import LenisManager from "./lenis-init.js";
import { handleElementInViewPort, checkDevice } from "./common.js";
document.addEventListener("DOMContentLoaded", function () {
  const {isMobile} = checkDevice();
  const LIST_PAGE = {
    home:'/',
    aboutUs:'/about-us',
    contactUs:'/contact-us',
    products:'/products',
    gallery:'/gallery',
  }

  const COUNT_SLIDER_IN_VIEW = 4;
  window.slider = new SliderManager();
  window.gsapManager = new GsapManager();
  window.lenisManager = new LenisManager();
  window.gsapManager.initialize();
   let lenis = window.lenisManager.initialize();

  setTimeout(() => {
    window.gsapManager.createBaseAnimation();
  }, 1000)

  if(document.querySelector('.keen-slider.sliderBanner')){

    let sliderBanner =  window.slider.initializeSlider(".keen-slider.sliderBanner", {
      loop: true,
      slides:{
        perView:1
      },
      mode: "snap"
    });
    if(document.getElementById('prevBtnBanner') && document.getElementById('nextBtnBanner')){
      
      // Custom button control
      document.getElementById('prevBtnBanner').addEventListener('click', function () {
        sliderBanner.prev(); // Move to previous slide
      });
      document.getElementById('nextBtnBanner').addEventListener('click', function () {
        sliderBanner.next(); // Move to next slide
      });
    }

    // Select the dots container
    const dotsContainer = document.querySelector('.dotsBanner');
    if(dotsContainer){

    // Create dots based on the number of slides
    for (let i = 0; i < sliderBanner.slides.length; i++) {
      const dot = document.createElement('div');
      dot.classList.add('dot');
      dot.addEventListener('click', () => {
        sliderBanner.moveToIdx(i); // Move to the respective slide when dot is clicked
      });
      dotsContainer.appendChild(dot);
      // Function to update the active dot
      const updateActiveDot = (idx) => {
        const dots = document.querySelectorAll('.dot');
        dots.forEach(dot => dot.classList.remove('active')); // Remove 'active' class from all dots
        dots[idx].classList.add('active'); // Add 'active' class to the current dot
      };
  
      // Initialize the first dot as active
      updateActiveDot(sliderBanner.track.details.rel);
  
      // Add an event listener to update the active dot on slide change
      sliderBanner.on('slideChanged', (sliderInstance) => {
        const slideIdx = sliderInstance.track.details.rel;
        updateActiveDot(slideIdx); // Update the active dot
      });
    }

  }

  }


  if(document.querySelector('.keen-slider.sliderProduct')){

    let sliderProducts = window.slider.initializeSlider(".keen-slider.sliderProduct", {
      loop: true,
      mode: "snap",
      slides:{
        perView:4
      },
      breakpoints: {
        '(max-width: 768px)': {
          slides: {
            perView: 1
          }
        },
      }
    });
        // Custom button control
      document.getElementById('prevBtnProduct').addEventListener('click', function () {
      sliderProducts.prev(); // Move to previous slide
    });
    document.getElementById('nextBtnProduct').addEventListener('click', function () {
      sliderProducts.next(); // Move to next slide
    });
  }


  if(document.querySelector('.keen-slider.promotionSlider')){

    let sliderPromotion = window.slider.initializeSlider(".keen-slider.promotionSlider", {
      loop: true,
      mode: "snap",
      slides:{
        perView:3,
        spacing: 15,
      }
    });
        // Custom button control
      document.getElementById('prevBtnPromotion').addEventListener('click', function () {
        sliderPromotion.prev(); // Move to previous slide
    });
    document.getElementById('nextBtnPromotion').addEventListener('click', function () {
      sliderPromotion.next(); // Move to next slide
    });
  }

  if(document.querySelector('.keen-slider.relatedProductsSlider')){

    let sliderPromotion = window.slider.initializeSlider(".keen-slider.relatedProductsSlider", {
      loop: true,
      mode: "snap",
      slides:{
        perView:4,
      },
      breakpoints: {
        '(max-width: 768px)': {
          slides: {
            perView: 1
          }
        }},
    });
        // Custom button control
      document.querySelector('.prevBtnRelatedProducts').addEventListener('click', function () {
        sliderPromotion.prev(); // Move to previous slide
    });
      document.querySelector('.nextBtnRelatedProducts').addEventListener('click', function () {
      sliderPromotion.next(); // Move to next slide
    });
  }

  function ThumbnailPlugin(main) {
    return (slider) => {
      function removeActive() {
        slider.slides.forEach((slide) => {
          slide.classList.remove("active")
        })
      }
      function addActive(idx) {
        slider.slides[idx].classList.add("active")
      }

      function addClickEvents() {
        slider.slides.forEach((slide, idx) => {
          slide.addEventListener("click", () => {
            main.moveToIdx(idx)
          })
        })
      }

      slider.on("created", () => {
        addActive(slider.track.details.rel)
        addClickEvents()
        main.on("animationStarted", (main) => {
          removeActive()
          const next = main.animator.targetIdx || 0
          addActive(main.track.absToRel(next))
          slider.moveToIdx(Math.min(slider.track.details.maxIdx, next))
        })
      })
    }
  }
  if(document.querySelector('#sliderProductDetail')){
    let setTextToSlide;
    let slider = window.slider.initializeSlider("#sliderProductDetail",{loop:false})
    let thumbnails = window.slider.initializeSlider(
      "#thumbnailsProductDetail",
      {
        created: (e) => {
          document.querySelectorAll('.slideThumbnailProductDetail .countSlide').forEach((el,index) => {
            if(index === COUNT_SLIDER_IN_VIEW - 1){
              el.style.opacity ='1';
              el.innerHTML=`<span class='quantitySlide text-[32px] text-white'>+${e?.slides.length -COUNT_SLIDER_IN_VIEW}</span>`;
            }
          })
        },
        slideChanged: (slider) => {
          //get visible array of slides
          // console.log('slider.track.details.slides', slider.track.details.abs);
          const firstSlideVisble = slider.track.details.abs;
          const quantitySlides = slider.track.details.slides.length;
          document.querySelectorAll('.slideThumbnailProductDetail .countSlide').forEach((el,index) => {
            el.style.opacity ='0';
          })

        clearTimeout(setTextToSlide);
         setTextToSlide = setTimeout(() => {
           document.querySelectorAll('.slideThumbnailProductDetail .countSlide').forEach((el,index) => {
             if(index === firstSlideVisble + COUNT_SLIDER_IN_VIEW -1 && quantitySlides - firstSlideVisble - COUNT_SLIDER_IN_VIEW > 0) {
               el.style.opacity ='1';
               el.innerHTML=`<span class='quantitySlide text-[32px] text-white'>+${quantitySlides - firstSlideVisble - COUNT_SLIDER_IN_VIEW}</span>`;
             }
           })
         },300)


        },

        loop:false,
        initial: 0,
        slides: {
          perView: 4,
          spacing: 10,
        },
      },
      [ThumbnailPlugin(slider)]
    )
            // Custom button control
            document.getElementById('prevBtnProductDetail').addEventListener('click', function () {
              slider.prev(); // Move to previous slide
            });
            document.getElementById('nextBtnProductDetail').addEventListener('click', function () {
              slider.next(); // Move to next slide
            });
  }


//sticky header
    // Get the header element
    var header = document.querySelector(".header");
    var headerContainer = document.querySelector(".headerContainer");
    var menuHeaderWrapper = document.querySelector(".menuHeaderWrapper");


    // Get the offset position of the header
    var sticky = header.offsetTop;    // Add or remove the "sticky" class to the header when scrolling
    headerContainer.setAttribute("style", `height:${header.offsetHeight}px`);
    window.onscroll = function() {
      let transparent = 1-window.pageYOffset/window.innerHeight/2;
      menuHeaderWrapper.setAttribute("style", `background-color:rgba(255, 255, 255, ${transparent >0.7 ? transparent : 0.7})`);
      if (window.pageYOffset > sticky) {
        header.classList.add("stickyHeader");
      } else {
        header.classList.remove("stickyHeader");

      }
    };

    //video
    const bannerVideo = document.querySelector(".thumbnailWrapper.thumbnailWrapperAboutUs");
    if(bannerVideo){
      let video;
      let player;
      const linkVideo = document.querySelector('.linkVideo').getAttribute('data-src');
      bannerVideo.addEventListener("click", () => {
        document.querySelector("#popup").style.display = 'flex';
        document.querySelector("#popup").innerHTML = `<video  class="iframeWrapper w-[100dvw] h-[100dvh]" width="100%" height="100%" controls><source src=${linkVideo} type="video/mp4"></video>`;
         video = document.querySelector(".iframeWrapper");
        let div = document.createElement("div");
        div.className = "closePopupBtn";
        document.querySelector("#popup").append(div);
        div.innerHTML="X"
    // player = new Vimeo.Player(video);
        // bannerVideo.classList.add("played");
        video.play();
      });
      document.querySelector("#popup").addEventListener("click", () => {
        document.querySelector("#popup").style.display = 'none';
        video.pause();
      })

    }
  
    //active header
    const currentPath = window.location.pathname;
    if(isMobile){
      const navLinks = document.querySelectorAll(".listMenuMobile a");
      navLinks.forEach(link => {
        if(link.getAttribute("href") === currentPath) {
          link.classList.add("active");
        }
      });
    } else {
      const navLinks = document.querySelectorAll(".titleHeader");
      navLinks.forEach(link => {
        if(link.getAttribute("href") === currentPath) {
          link.classList.add("active");
        }
      });
    }


      //menuMobile
      document.querySelector('.menuBtnMobile').addEventListener('click', () => {
        document.querySelector('.menuMobile').classList.remove('fadeOut');
        document.querySelector('.menuMobile').classList.add('fadeIn');
        document.querySelector('.menuMobile').classList.add('active');
        // make user can't scroll
        document.body.style.overflow = 'hidden';
        lenis.stop();
      })

      document.querySelector('.closeMenuBtn').addEventListener('click', () => {
        document.querySelector('.menuMobile').classList.remove('fadeIn');
        document.querySelector('.menuMobile').classList.add('fadeOut');
        setTimeout(() => {
          document.querySelector('.menuMobile').classList.remove('active');
        },300)
        // make user can scroll
        document.body.style.overflow = 'auto';
        lenis.start();

      })


      //create popup

      
});