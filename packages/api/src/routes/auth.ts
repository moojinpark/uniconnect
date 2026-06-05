import { Router } from 'express';
import bcrypt from 'bcrypt';
import jwt from 'jsonwebtoken';
import prisma from '../lib/prisma';
import { z } from 'zod';

const router = Router();

// Input validation schema — prevents bad data
const registerSchema = z.object({
  email: z.string().email('Invalid email address'),
  matricNo: z.string().min(5).optional(),
  fullName: z.string().min(2, 'Name too short'),
  username: z.string().min(3).max(20),
  password: z.string().min(6, 'Password must be at least 6 characters'),
  department: z.string().optional(),
  level: z.number().min(100).max(600).optional(),
});

// ============================================
// REGISTER — Create a new account
// ============================================
router.post('/register', async (req, res) => {
  try {
    // 1. Validate input
    const data = registerSchema.parse(req.body);

    // 2. Check if email or username already exists
    const existing = await prisma.user.findFirst({
      where: {
        OR: [{ email: data.email }, { username: data.username }],
      },
    });

    if (existing) {
      return res.status(400).json({
        error: 'Email or username already taken',
      });
    }

    // 3. Hash the password (NEVER store plain text!)
    const hashedPassword = await bcrypt.hash(data.password, 10);

    // 4. Create the user
    const user = await prisma.user.create({
      data: {
        email: data.email,
        matricNo: data.matricNo || null,
        fullName: data.fullName,
        username: data.username,
        password: hashedPassword,
        department: data.department || null,
        level: data.level || null,
      },
    });

    // 5. Create their wallet automatically
    await prisma.wallet.create({
      data: { userId: user.id },
    });

    // 6. Return success (NEVER return the password!)
    res.status(201).json({
      success: true,
      message: 'Account created successfully',
      user: {
        id: user.id,
        email: user.email,
        fullName: user.fullName,
        username: user.username,
      },
    });
  } catch (error) {
    if (error instanceof z.ZodError) {
      return res.status(400).json({
        error: 'Validation failed',
        details: error.issues,
      });
    }

    console.error('Registration error:', error);
    res.status(500).json({ error: 'Something went wrong' });
  }
});

// ============================================
// LOGIN — Authenticate and get a token
// ============================================
router.post('/login', async (req, res) => {
  try {
    const { email, password } = req.body;

    // 1. Find the user by email
    const user = await prisma.user.findUnique({
      where: { email },
    });

    if (!user) {
      return res.status(404).json({ error: 'User not found' });
    }

    // 2. Compare passwords using bcrypt
    const valid = await bcrypt.compare(password, user.password);
    if (!valid) {
      return res.status(401).json({ error: 'Wrong password' });
    }

    // 3. Create JWT token
    const token = jwt.sign(
      {
        userId: user.id,
        role: user.role,
        email: user.email,
      },
      process.env.JWT_SECRET!, // The secret key from .env
      { expiresIn: '7d' } // Token expires after 7 days
    );

    // 4. Return token and user info
    res.json({
      token,
      user: {
        id: user.id,
        fullName: user.fullName,
        username: user.username,
        email: user.email,
        role: user.role,
        avatar: user.avatar,
        department: user.department,
        level: user.level,
      },
    });
  } catch (error) {
    console.error('Login error:', error);
    res.status(500).json({ error: 'Something went wrong' });
  }
});

export default router;
