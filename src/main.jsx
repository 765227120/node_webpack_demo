import React from 'react';
import { createRoot } from 'react-dom/client';
import App from './App.jsx';
import { ClickToComponent } from 'click-to-react-component';

createRoot(document.getElementById('app')).render(<App />);
