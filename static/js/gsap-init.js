export default class GsapManager {
  constructor() {
    // this.initialize();
  }

  initialize() {
    if (!this.gsapInit) {
      this.gsapInit = document.addEventListener("DOMContentLoaded", (event) => {
        gsap.registerPlugin(ScrollTrigger);
        // gsap code here!

        // Fade-in animation for the element as it enters the viewport
  
      });
    } else return this.gsapInit;
  }

  createBaseAnimation() {
    let listFadeUp = gsap.utils.toArray(".fade-up");
    if(listFadeUp.length > 0){

      listFadeUp.forEach((element) => {
  
        gsap
        .timeline({
          scrollTrigger: {
            trigger: element,
            start: "top 85%",            // Animation starts when the top of the element is 75% from the top of the viewport
          },
        })
        .fromTo(
          element,
          { opacity: 0, y: 50 },
          { opacity: 1, y: 0, duration: 0.3, ease: "sine.out" }
        );
      })
    }

    let listFadeIn = gsap.utils.toArray(".fade-in");
    if(listFadeIn.length > 0){  

   
       listFadeIn.forEach((element) => {
         gsap
         .timeline({
           scrollTrigger: {
             trigger: element,
             start: "top 85%",            // Animation starts when the top of the element is 75% from the top of the viewport
             end: "top 25%",              // Animation ends when the top of the element reaches 25% from the top
           },
         })
         .fromTo(
           element,
           { opacity: 0, y: 0 },
           { opacity: 1, y: 0, duration: 0.5, ease: "sine.out" }
         );
       });
    }


    gsap.to(".bgAboutUs", {  // Moves 20% slower than scroll
      ease: "none",
      scrollTrigger: {
        trigger: ".contentAboutUs",
        start: "top bottom",
        scrub: 0
      },
      y: "-=10%",
    });

    gsap.to(".bgBottomPage", {  // Moves 20% slower than scroll
      ease: "none",
      scrollTrigger: {
        trigger: ".lastSection",
        start: "top top",
        scrub: 0
      },
      // y: "-=10%",
      scale:1.2
    });

    gsap.to(".bannerProduct", { 
      ease: "none",
      scrollTrigger: {
        trigger: ".sectionBannerAboutUs",
        start: "top top",
        scrub: 0
      },
      y: "-=30px",

    });

    
    gsap
    .timeline({
      scrollTrigger: {
        trigger: '.vision2AboutusImg',
        start: "top 65%",            // Animation starts when the top of the element is 75% from the top of the viewport
      },
    })
    .fromTo(
      '.vision2AboutusImg',
      { rotate: 30, scale: 0.75 },
      { rotate: 0, scale: 1, duration: 0.5, ease: "sine.out" }
    );

    if(document.querySelector(".bgMountianAboutUs")) {
      gsap.to(".bgMountianAboutUs", { 
        ease: "none",
        scrollTrigger: {
          trigger: ".sectionTarget",
          start: "top bottom",
          scrub: 0
        },
        y: "-=150px",
      });
    }


    if(document.querySelector(".mountainProducts")) {

      gsap.to(".mountainProducts", { 
        ease: "none",
        scrollTrigger: {
          trigger: ".sectionTypePromotion",
          start: "top bottom",
          end: "50% bottom",
          scrub: 0
        },
        y: "-=100px",
      });
    }

    if(document.querySelector('.bgMountianProductDetail')){
      gsap.to(".bgMountianProductDetail", { 
        ease: "none",
        scrollTrigger: {
          trigger: ".bannerProductDetail",
          start: "top top",
          scrub: 0
        },
        y: "-=100px",
      });
    }

    if(document.querySelector('.bgProductsMb')){
      gsap.to(".bgProductsMb", { 
        ease: "none",
        scrollTrigger: {
          trigger: ".sectionProducts",
          start: "top 20%",
          scrub: 0
        },
        y: "-=100px",
      });
    }
    }


    
  }

