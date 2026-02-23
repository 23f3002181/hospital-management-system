const { defineConfig } = require('@vue/cli-service')

module.exports = defineConfig({
  transpileDependencies: true,
  devServer: {    
    host: '::',      // 👈 IPv6 + IPv4 dono cover karne ki koshish
    port: 8080,
    allowedHosts: 'all',
    proxy: {
      '/api': {
        target: 'http://127.0.0.1:5000',
        changeOrigin: true
      }
    }
  }
})
