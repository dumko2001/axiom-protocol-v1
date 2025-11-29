import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import { AnonAadhaarProvider } from '@anon-aadhaar/react'
import './index.css'
import App from './App.jsx'

createRoot(document.getElementById('root')).render(
  <StrictMode>
    <AnonAadhaarProvider>
      <App />
    </AnonAadhaarProvider>
  </StrictMode>,
)
