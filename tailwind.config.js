module.exports = {
    content: [
      './templates/**/*.html',
      './static/**/*.js',
      './static/**/*.scss',
    ],
    theme: {
      extend: {
    
          screens: {
            'dt-exl': { min: '1800px' },
            'dt-xl': { max: '1660px' },
            'dt-l': { max: '1440px' },
            'tl-l': { max: '1200px' },
            'tl-p': { max: '1000px' },
            'tl-m': { max: '1299px' },
              mb: { max: '767px' },
        },
       
        colors: {
          gray1:'#333',
          gray2:'#4F4F4F',
          gray3:'#828282',
          gray4:'#BDBDBD',
          gray6:'#F2F2F2',
          lightbrown:'#9b6552',
          primary:'#02594e',
          secondary:'#df262a',
          brown:'#4c2416',
          lightyellow:'#fcf4d4'

        },
        fontFamily: {
          'gotham': ['SVNGotham', 'sans-serif'],
          'futura': ['SFUFutura', 'sans-serif'],
          'montserrat': ['Montserrat', 'sans-serif'],
        }
      },
    },
    plugins: [],
  }
