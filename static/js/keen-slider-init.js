 class SliderManager {
  constructor() {
    this.sliders = new Map();
    this.defaultOptions = {
      loop: true,
      slidesPerView: 1,
      spacing: 15,
      duration: 1000,
      dragStart: () => {
        console.log("Drag started");
      },
      dragEnd: () => {
        console.log("Drag ended");
      },
    };

  }

  // Khởi tạo slider với options tùy chỉnh
  initializeSlider(selector, customOptions = {}, plugin=[]) {
    if (typeof selector !== "string") {
      throw new Error("Selector must be a string");
    }

    const element = document.querySelector(selector);
    if (!element) {
      console.warn(`Element with selector "${selector}" not found`);
      return null;
    }

    // Kết hợp options mặc định với options tùy chỉnh
    const options = {
      ...this.defaultOptions,
      ...customOptions,
    };

    try {
      const slider = new KeenSlider(element, options, plugin);
      this.sliders.set(selector, slider);
      return slider;
    } catch (error) {
      console.error("Error initializing slider:", error);
      return null;
    }
  };

  // Khởi tạo nhiều slider cùng lúc
  initializeMultipleSliders(selectorsArray, customOptions = {}) {
    return selectorsArray.map((selector) =>
      this.initializeSlider(selector, customOptions)
    );
  };

  // Hủy một slider
  destroySlider(selector) {
    const slider = this.sliders.get(selector);
    if (slider) {
      slider.destroy();
      this.sliders.delete(selector);
    }
  };

  // Hủy tất cả slider
  destroyAllSliders() {
    this.sliders.forEach((slider) => slider.destroy());
    this.sliders.clear();
  };

  // Cập nhật options cho slider
  updateSliderOptions(selector, newOptions) {
    this.destroySlider(selector);
    return this.initializeSlider(selector, newOptions);
  };


}
// Export để sử dụng với module system
export default SliderManager;
