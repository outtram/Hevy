/**
 * Cloudflare Worker - Hevy API Proxy
 * Handles CORS and proxies requests to Hevy API
 */

addEventListener('fetch', event => {
  event.respondWith(handleRequest(event.request))
})

async function handleRequest(request) {
  const url = new URL(request.url)

  // Serve index.html for root path
  if (url.pathname === '/' || url.pathname === '/index.html') {
    return fetch(request)
  }

  // Proxy API requests
  if (url.pathname.startsWith('/api/')) {
    return proxyHevyAPI(request, url)
  }

  // Pass through other requests
  return fetch(request)
}

async function proxyHevyAPI(request, url) {
  // Get API key from environment variable
  const apiKey = HEVY_API_KEY

  if (!apiKey) {
    return new Response(JSON.stringify({ error: 'API key not configured' }), {
      status: 500,
      headers: { 'Content-Type': 'application/json' }
    })
  }

  // Build Hevy API URL
  const hevyPath = url.pathname.replace('/api', '')
  const hevyUrl = `https://api.hevyapp.com/v1${hevyPath}${url.search}`

  // Forward request to Hevy API
  const hevyRequest = new Request(hevyUrl, {
    method: request.method,
    headers: {
      'api-key': apiKey,
      'Content-Type': 'application/json'
    }
  })

  try {
    const response = await fetch(hevyRequest)
    const data = await response.text()

    // Return with CORS headers
    return new Response(data, {
      status: response.status,
      headers: {
        'Content-Type': 'application/json',
        'Access-Control-Allow-Origin': '*',
        'Access-Control-Allow-Methods': 'GET, POST, OPTIONS',
        'Access-Control-Allow-Headers': 'Content-Type',
      }
    })
  } catch (error) {
    return new Response(JSON.stringify({ error: error.message }), {
      status: 500,
      headers: {
        'Content-Type': 'application/json',
        'Access-Control-Allow-Origin': '*'
      }
    })
  }
}
