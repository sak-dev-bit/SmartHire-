import { Controller, Post, Body, UseGuards, Request } from '@nestjs/common';
import { ChatService } from './chat.service';
import { JwtAuthGuard } from '../auth/jwt-auth.guard';

@Controller('chat')
export class ChatController {
  constructor(private readonly chatService: ChatService) {}

  @UseGuards(JwtAuthGuard)
  @Post('ask')
  async askQuestion(@Body() body: { question: string }, @Request() req) {
    // The request is authenticated. req.user contains the decoded JWT payload
    // You can use req.user.userId to track query history in the DB if needed.
    
    return await this.chatService.askQuestion(body.question);
  }
}
