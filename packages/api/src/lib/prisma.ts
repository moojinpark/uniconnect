import { PrismaClient } from '@prisma/client';

const prisma = new PrismaClient();

// Log all queries in development
if (process.env.NODE_ENV === 'development') {
  prisma.$on('query', (e: any) => {
    console.log('Query: ' + e.query);
    console.log('Duration: ' + e.duration + 'ms');
  });
}

export default prisma;