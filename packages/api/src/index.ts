import express from 'express';
import cors from 'cors';
import helmet from 'helmet';
import morgan from 'morgan';
import dotenv from 'dotenv';
import authRouter from './routes/auth';

// Load environment variables
dotenv.config();

const app = express();

// Middlewares
app.use(cors());
app.use(helmet());
app.use(morgan('dev'));
app.use(express.json());

// Health check
app.get('/health', (req, res) => {
	res.json({ status: 'ok', service: 'UniConnect API' });
});

// Routes
app.use('/auth', authRouter);

const PORT = process.env.PORT || 4000;

app.listen(PORT, () => {
	console.log(`UniConnect API running on port ${PORT}`);
});