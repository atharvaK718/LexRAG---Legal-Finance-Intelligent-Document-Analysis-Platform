/** @type {import('next').NextConfig} */
const nextConfig = {
  reactStrictMode: true,
  // For Docker deployments
  output: 'standalone',
  // Configure domains for images if needed
  images: {
    remotePatterns: [
      {
        protocol: 'https',
        hostname: '**',
      },
    ],
  },
  // Ensure strict mode doesn't double-fire critical websockets in dev
  // reactStrictMode: false, 
}

module.exports = nextConfig
