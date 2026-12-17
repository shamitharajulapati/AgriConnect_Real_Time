enum MessageStatus { sending, sent, delivered, read }

class ChatMessage {
  final String id;
  final String senderId;
  final String text;
  final DateTime timestamp;
  final bool isRead;
  final MessageStatus status;
  final String? attachmentUrl;

  const ChatMessage({
    required this.id,
    required this.senderId,
    required this.text,
    required this.timestamp,
    required this.isRead,
    required this.status,
    this.attachmentUrl,
  });
}

class ChatRoom {
  final String roomId;
  final String otherUserId;
  final String otherUserName;
  final String otherUserRole;
  final String lastMessage;
  final DateTime lastMessageTime;
  final int unreadCount;
  final String? cropTopic;

  const ChatRoom({
    required this.roomId,
    required this.otherUserId,
    required this.otherUserName,
    required this.otherUserRole,
    required this.lastMessage,
    required this.lastMessageTime,
    required this.unreadCount,
    this.cropTopic,
  });

}
