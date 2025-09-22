const defaultOptions = {
    root: null,
    rootMargin: '0px',
    threshold: [0.3],
};

 export const  handleElementInViewPort = (element,callBackFunction, options={}) => {
    const observer = new IntersectionObserver((entries) => {
        entries.forEach((entry, observers) => {
            if (entry.isIntersecting) {
                callBackFunction(observer);
                observer.unobserve(entry.target);
            }
        })
    }, {...defaultOptions, options});
     observer.observe(element);
}

export const checkDevice = () => {
    const isMobile = window.innerWidth<=768;
    return {isMobile }
}