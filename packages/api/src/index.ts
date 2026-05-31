import express from 'express';
import cors from 'cors';
import helmet from 'helmet';
import morgan from 'morgan';

const app = express();

// Middleware — these run on EVERY request
app.use(cors());           // Allow frontend to call us
app.use(helmet());         // Add security headers
app.use(morgan('dev'));    // Log each request
app.use(express.json());   // Parse JSON request bodies

// Health check — proves the server is alive
app.get('/health', (req, res) => {
  res.json({ status: 'ok', service: 'UniConnect API' });
  });

  // Start the server
  const PORT = 4000;
  app.listen(PORT, () => {
    console.log('UniConnect API running on port 4000');
    });