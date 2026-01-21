from concurrent import futures
import logging
import grpc
import summary_pb2
import summary_pb2_grpc

class SummaryService(summary_pb2_grpc.SummaryServiceServicer):
    def SummarizeText(self, request, context):
        text = request.text
        # Mock summary logic for now
        summary = f"Summary of: {text[:20]}..."
        return summary_pb2.SummarizeResponse(summary=summary)

def serve():
    port = '50053'
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    summary_pb2_grpc.add_SummaryServiceServicer_to_server(SummaryService(), server)
    server.add_insecure_port('[::]:' + port)
    print("Server started, listening on " + port)
    server.start()
    server.wait_for_termination()

if __name__ == '__main__':
    logging.basicConfig()
    serve()
